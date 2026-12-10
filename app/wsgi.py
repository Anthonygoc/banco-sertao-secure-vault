import hmac
import io
import json
import os
import re
import secrets
import sqlite3
import time
from pathlib import Path
from functools import wraps

from flask import Flask, abort, g, make_response, redirect, render_template, request, send_file, url_for
from cryptography.exceptions import InvalidTag
from argon2.exceptions import InvalidHashError, VerificationError
from werkzeug.utils import secure_filename
from services.banco import conectar, inicializar, inserir_usuario, buscar_por_email
from services.senhas import criar_hasher, gerar_hash, verificar_senha
from services.sessao import criar_token, validar_token, novo_csrf, csrf_assinatura
from services.cofre import cifrar, decifrar

MAX_ARQUIVO = 100 * 1024
COOKIE = '__Host-vault-session'
CSRF_COOKIE = '__Host-vault-csrf'


def chave_env(nome):
    try:
        valor = bytes.fromhex(os.environ[nome])
        if len(valor) != 32:
            raise ValueError()
        return valor
    except (KeyError, ValueError):
        raise RuntimeError(f'Configure {nome} com 32 bytes aleatórios em hexadecimal') from None


def criar_app(config=None):
    app = Flask(__name__, static_url_path='/vault-static')
    parametros = {'m': 65536, 't': 2, 'p': 1}
    arquivo_config = Path(__file__).with_name('argon2-config.json')
    if arquivo_config.exists():
        parametros.update(json.loads(arquivo_config.read_text()))
    app.config.update(BANCO=os.environ.get('VAULT_DB', '/dados/usuarios.sqlite3'),
                      MAX_CONTENT_LENGTH=128 * 1024, MAX_FORM_MEMORY_SIZE=128 * 1024,
                      MAX_FORM_PARTS=12, ARGON2_M=parametros['m'], ARGON2_T=parametros['t'],
                      PRAZO=3600)
    if config:
        app.config.update(config)
    hmac_key = app.config.get('HMAC_KEY') or chave_env('VAULT_HMAC_KEY')
    kek = app.config.get('KEK') or chave_env('VAULT_KEK')
    if len(hmac_key) != 32 or len(kek) != 32 or hmac.compare_digest(hmac_key, kek):
        raise RuntimeError('HMAC e KEK devem ser independentes, de 32 bytes cada')
    m, t = app.config['ARGON2_M'], app.config['ARGON2_T']
    if type(m) is not int or type(t) is not int or not 32768 <= m <= 262144 or t < 1:
        raise RuntimeError('Parâmetros Argon2 fora da Ficha 03')
    hasher = criar_hasher(memoria=m, iteracoes=t)
    # Evita caminho de verificação muito mais rápido para e-mail inexistente.
    hash_ficticio = gerar_hash(hasher, secrets.token_hex(32))
    Path(app.config['BANCO']).parent.mkdir(parents=True, exist_ok=True)
    inicializar(app.config['BANCO'])
    con = conectar(app.config['BANCO'])
    try:
        with con:
            con.executescript('''
              CREATE TABLE IF NOT EXISTS sessoes (
                jti TEXT PRIMARY KEY, usuario_id INTEGER NOT NULL REFERENCES usuarios(id), exp INTEGER NOT NULL
              );
              CREATE TABLE IF NOT EXISTS arquivos (
                id TEXT PRIMARY KEY, usuario_id INTEGER NOT NULL REFERENCES usuarios(id),
                nome TEXT NOT NULL, tamanho INTEGER NOT NULL, criado_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                nonce BLOB NOT NULL, cifrado BLOB NOT NULL, tag BLOB NOT NULL,
                nonce_dek BLOB NOT NULL, dek_cifrada BLOB NOT NULL, tag_dek BLOB NOT NULL
              );
              CREATE INDEX IF NOT EXISTS arquivos_usuario ON arquivos(usuario_id);
            ''')
    finally:
        con.close()

    def db():
        if 'db' not in g:
            g.db = conectar(app.config['BANCO'])
            g.db.execute('PRAGMA foreign_keys=ON')
        return g.db

    @app.teardown_appcontext
    def fechar(_erro):
        con = g.pop('db', None)
        if con is not None:
            con.close()

    @app.before_request
    def contexto():
        g.token = request.cookies.get(COOKIE, '')
        g.sessao = validar_token(hmac_key, g.token)
        g.usuario = None
        if g.sessao:
            s = g.sessao
            g.usuario = db().execute('''SELECT u.id,u.nome,u.email FROM usuarios u
                JOIN sessoes s ON s.usuario_id=u.id WHERE u.id=? AND s.jti=? AND s.exp=? AND s.exp>?''',
                (s['uid'], s['jti'], s['exp'], int(time.time()))).fetchone()
        if g.usuario is None:
            g.token = ''
            g.sessao = None
        nonce = request.cookies.get(CSRF_COOKIE, '')
        g.csrf_novo = not bool(re.fullmatch(r'[0-9a-f]{64}', nonce))
        g.csrf_nonce = novo_csrf() if g.csrf_novo else nonce
        g.csrf = csrf_assinatura(hmac_key, g.csrf_nonce, g.token)
        if request.method == 'POST':
            enviado = request.form.get('csrf', '')
            if g.csrf_novo or len(enviado) != 64 or not re.fullmatch(r'[0-9a-f]{64}', enviado) or not hmac.compare_digest(g.csrf, enviado):
                abort(403)

    @app.after_request
    def proteger(resposta):
        if g.get('csrf_novo'):
            resposta.set_cookie(CSRF_COOKIE, g.csrf_nonce, secure=True, httponly=True, samesite='Lax', path='/')
        resposta.headers['Cache-Control'] = 'no-store'
        resposta.headers['X-Content-Type-Options'] = 'nosniff'
        resposta.headers['Referrer-Policy'] = 'no-referrer'
        resposta.headers['Content-Security-Policy'] = "default-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'"
        return resposta

    def autenticado(fn):
        @wraps(fn)
        def envolver(*args, **kwargs):
            if g.usuario is None:
                return redirect(url_for('login'))
            return fn(*args, **kwargs)
        return envolver

    @app.get('/')
    def inicio():
        return render_template('inicio.html')

    @app.route('/cadastro', methods=['GET', 'POST'])
    def cadastro():
        nome = email = ''
        erro = None
        if request.method == 'POST':
            nome = request.form.get('nome', '').strip()
            email = request.form.get('email', '').strip().casefold()
            senha = request.form.get('senha', '')
            confirmacao = request.form.get('confirmacao', '')
            if not 2 <= len(nome) <= 100 or not 3 <= len(email) <= 254 or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', email):
                erro = 'Informe um nome e e-mail válidos.'
            elif not 12 <= len(senha) <= 128 or senha != confirmacao:
                erro = 'Use de 12 a 128 caracteres e confirme a senha corretamente.'
            else:
                try:
                    inserir_usuario(db(), nome, email, gerar_hash(hasher, senha))
                except sqlite3.IntegrityError:
                    erro = 'Não foi possível cadastrar esse e-mail.'
                else:
                    return redirect(url_for('login', cadastro='ok'), code=303)
        return render_template('cadastro.html', nome=nome, email=email, erro=erro), (400 if erro else 200)

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        erro = None
        email = ''
        if request.method == 'POST':
            email = request.form.get('email', '').strip().casefold()
            senha = request.form.get('senha', '')
            usuario = buscar_por_email(db(), email) if 0 < len(email) <= 254 else None
            valido = False
            if 0 < len(senha) <= 128:
                try:
                    valido = verificar_senha(hasher, usuario['senha_hash'] if usuario else hash_ficticio, senha)
                except (InvalidHashError, VerificationError):
                    valido = False
            if usuario and valido:
                token, s = criar_token(hmac_key, usuario['id'], app.config['PRAZO'])
                with db():
                    db().execute('DELETE FROM sessoes WHERE exp <= ?', (int(time.time()),))
                    if g.sessao:
                        db().execute('DELETE FROM sessoes WHERE jti=?', (g.sessao['jti'],))
                    db().execute('INSERT INTO sessoes VALUES (?,?,?)', (s['jti'], s['uid'], s['exp']))
                resposta = redirect(url_for('cofre'), code=303)
                resposta.set_cookie(COOKIE, token, max_age=app.config['PRAZO'], secure=True, httponly=True, samesite='Lax', path='/')
                return resposta
            erro = 'E-mail ou senha inválidos.'
        return render_template('login.html', erro=erro, email=email), (401 if erro else 200)

    @app.get('/dashboard')
    @app.get('/cofre')
    @autenticado
    def cofre():
        arquivos = db().execute('SELECT id,nome,tamanho,criado_em FROM arquivos WHERE usuario_id=? ORDER BY criado_em DESC', (g.usuario['id'],)).fetchall()
        return render_template('cofre.html', arquivos=arquivos)

    @app.post('/cofre/upload')
    @autenticado
    def upload():
        arq = request.files.get('arquivo')
        if not arq or not arq.filename:
            abort(400)
        nome = secure_filename(arq.filename)[:180] or 'arquivo.bin'
        conteudo = arq.stream.read(MAX_ARQUIVO + 1)
        if not conteudo or len(conteudo) > MAX_ARQUIVO:
            abort(413)
        uid, identificador = g.usuario['id'], secrets.token_hex(16)
        envelope = cifrar(kek, uid, identificador, conteudo)
        with db():
            db().execute('''INSERT INTO arquivos (id,usuario_id,nome,tamanho,nonce,cifrado,tag,nonce_dek,dek_cifrada,tag_dek)
                VALUES (?,?,?,?,?,?,?,?,?,?)''', (identificador, uid, nome, len(conteudo), *envelope))
        return redirect(url_for('cofre', envio='ok'), code=303)

    @app.get('/cofre/arquivo/<identificador>')
    @autenticado
    def download(identificador):
        registro = db().execute('SELECT * FROM arquivos WHERE id=? AND usuario_id=?', (identificador, g.usuario['id'])).fetchone()
        if registro is None:
            abort(404)
        try:
            dados = decifrar(kek, registro)
            if len(dados) != registro['tamanho']:
                raise InvalidTag()
        except (InvalidTag, ValueError):
            return render_template('erro.html', titulo='Integridade comprometida', mensagem='O arquivo não passou na autenticação criptográfica. Nenhum conteúdo foi entregue.'), 409
        return send_file(io.BytesIO(dados), download_name=registro['nome'], mimetype='application/octet-stream', as_attachment=True, max_age=0)

    @app.post('/logout')
    @autenticado
    def logout():
        with db():
            db().execute('DELETE FROM sessoes WHERE jti=?', (g.sessao['jti'],))
        resposta = redirect(url_for('inicio'), code=303)
        resposta.delete_cookie(COOKIE, path='/', secure=True, httponly=True, samesite='Lax')
        return resposta

    @app.errorhandler(400)
    @app.errorhandler(403)
    @app.errorhandler(404)
    @app.errorhandler(413)
    def erro_http(erro):
        mensagens = {400:'Confira os dados enviados.',403:'Solicitação não autorizada. Abra a página novamente.',404:'Recurso não encontrado.',413:'Use um arquivo de até 100 KiB.'}
        return render_template('erro.html', titulo=f'Erro {erro.code}', mensagem=mensagens[erro.code]), erro.code

    return app


# O ambiente do serviço deve fornecer as duas chaves. Nenhuma chave padrão.
app = criar_app()
