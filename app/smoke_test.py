"""Testes automatizados com dados sintéticos e banco descartável."""
import io
import os
import re
import secrets
import sqlite3
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory(prefix='vault-test-') as pasta:
    os.environ['VAULT_DB'] = str(Path(pasta)/'teste.sqlite3')
    os.environ['VAULT_HMAC_KEY'] = secrets.token_hex(32)
    os.environ['VAULT_KEK'] = secrets.token_hex(32)
    from wsgi import app, criar_app, COOKIE
    from services.sessao import criar_token
    from argon2 import extract_parameters, PasswordHasher
    app.config['TESTING'] = True
    base='https://app.banco-sertao.lab:8443'
    senha='Exemplo sintético, 2026!'
    dados=b'Conteudo sintetico exclusivo: sem dados reais.'
    a=app.test_client(); b=app.test_client()
    def get(c,p): return c.get(p,base_url=base)
    def csrf(c,p):
        r=get(c,p); assert r.status_code==200,(p,r.status_code)
        return re.search(rb'name="csrf" value="([0-9a-f]{64})"',r.data).group(1).decode()
    def post(c,p,campos,origem=None):
        return c.post(p,base_url=base,data={'csrf':csrf(c,origem or p),**campos})
    def cadastro(c,email): return post(c,'/cadastro',{'nome':'Pessoa fictícia','email':email,'senha':senha,'confirmacao':senha})
    def login(c,email,passw=senha): return post(c,'/login',{'email':email,'senha':passw})
    assert get(a,'/').status_code==200
    assert get(a,'/admin').status_code==404
    assert get(a,'/admin.html').status_code==404
    assert post(a,'/cadastro',{'nome':'','email':'x','senha':'x','confirmacao':'y'}).status_code==400
    assert cadastro(a,'AlunoA@example.test').status_code==303
    assert cadastro(b,'AlunoB@example.test').status_code==303
    assert cadastro(a,'ALUNOA@example.test').status_code==400
    with sqlite3.connect(os.environ['VAULT_DB']) as db:
        rows=db.execute('SELECT senha_hash FROM usuarios').fetchall(); assert len(rows)==2
        hashes=[r[0] for r in rows]; assert len(set(hashes))==2
        assert all(h.startswith('$argon2id$') and PasswordHasher().verify(h,senha) for h in hashes)
        assert all(extract_parameters(h).parallelism==1 for h in hashes)
        assert senha.encode() not in Path(os.environ['VAULT_DB']).read_bytes()
    print('PASS cadastro, validação, duplicidade, hash Argon2id e salts distintos')
    assert login(a,'alunoa@example.test','incorreta').status_code==401
    assert login(a,'ausente@example.test','incorreta').status_code==401
    resposta=login(a,'ALUNOA@example.test'); assert resposta.status_code==303
    cookie=next(v for v in resposta.headers.getlist('Set-Cookie') if v.startswith(COOKIE+'='))
    assert all(x in cookie for x in ['Secure','HttpOnly','SameSite=Lax','Max-Age='])
    token=a.get_cookie(COOKIE,domain='app.banco-sertao.lab').value
    c=app.test_client(); c.set_cookie(COOKIE,token[:-1]+('A' if token[-1]!='A' else 'B'),domain='app.banco-sertao.lab')
    assert get(c,'/cofre').status_code==302
    vencido,_=criar_token(bytes.fromhex(os.environ['VAULT_HMAC_KEY']),1,prazo=-1)
    c.set_cookie(COOKIE,vencido,domain='app.banco-sertao.lab'); assert get(c,'/cofre').status_code==302
    assert get(app.test_client(),'/cofre').status_code==302
    assert a.post('/logout',base_url=base).status_code==403
    print('PASS login, atributos do cookie, HMAC adulterado/expirado, CSRF')
    for nome in ('um.txt','dois.txt'):
        assert post(a,'/cofre/upload',{'arquivo':(io.BytesIO(dados),nome)},'/cofre').status_code==303
    with sqlite3.connect(os.environ['VAULT_DB']) as db:
        registros=db.execute('SELECT id,nonce,cifrado,tag,nonce_dek,dek_cifrada FROM arquivos').fetchall()
        assert len(registros)==2 and registros[0][1]!=registros[1][1] and registros[0][4]!=registros[1][4]
        assert all(len(r[1])==12 and len(r[3])==16 and dados not in r[2] for r in registros)
        id_arq=registros[0][0]; cifrado=registros[0][2]
    caminho='/cofre/arquivo/'+id_arq
    assert get(a,caminho).data==dados
    assert login(b,'alunob@example.test').status_code==303
    assert get(b,caminho).status_code==404
    assert b'um.txt' not in get(b,'/cofre').data
    app2=criar_app({'TESTING':True}); reinicio=app2.test_client()
    reinicio.set_cookie(COOKIE,token,domain='app.banco-sertao.lab')
    assert get(reinicio,caminho).data==dados
    with sqlite3.connect(os.environ['VAULT_DB']) as db:
        db.execute('UPDATE arquivos SET cifrado=? WHERE id=?',(bytes([cifrado[0]^1])+cifrado[1:],id_arq))
    resposta=get(a,caminho); assert resposta.status_code==409 and dados not in resposta.data
    assert dados not in Path(os.environ['VAULT_DB']).read_bytes()
    print('PASS AES-GCM, upload/download, isolamento, reinício lógico, adulteração rejeitada')
    assert post(a,'/logout',{},'/cofre').status_code==303
    assert get(a,'/cofre').status_code==302
    c.set_cookie(COOKIE,token,domain='app.banco-sertao.lab'); assert get(c,'/cofre').status_code==302
    print('PASS logout e rejeição do token revogado')
    print('Todos os testes automatizados do Flask passaram (não substituem testes individuais).')
