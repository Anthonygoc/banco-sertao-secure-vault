import base64
import hashlib
import hmac
import json
import re
import secrets
import time


def b64(data):
    return base64.urlsafe_b64encode(data).decode('ascii').rstrip('=')


def unb64(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9_-]+', value):
        raise ValueError('base64 inválido')
    raw = base64.urlsafe_b64decode(value + '=' * (-len(value) % 4))
    if b64(raw) != value:
        raise ValueError('base64 não canônico')
    return raw


def criar_token(chave, usuario, prazo=3600):
    dados = {'uid': usuario, 'exp': int(time.time()) + prazo, 'jti': secrets.token_hex(32)}
    payload = b64(json.dumps(dados, separators=(',', ':')).encode())
    assinatura = b64(hmac.digest(chave, payload.encode('ascii'), 'sha256'))
    return payload + '.' + assinatura, dados


def validar_token(chave, token):
    try:
        if not isinstance(token, str) or len(token) > 2048:
            return None
        payload, assinatura = token.split('.')
        if not hmac.compare_digest(hmac.digest(chave, payload.encode('ascii'), 'sha256'), unb64(assinatura)):
            return None
        dados = json.loads(unb64(payload))
        if not isinstance(dados, dict) or set(dados) != {'uid', 'exp', 'jti'}:
            return None
        if type(dados['uid']) is not int or dados['uid'] < 1 or type(dados['exp']) is not int or int(time.time()) >= dados['exp']:
            return None
        if not isinstance(dados['jti'], str) or not re.fullmatch(r'[0-9a-f]{64}', dados['jti']):
            return None
        return dados
    except (ValueError, TypeError, UnicodeError, KeyError, OverflowError):
        return None


def novo_csrf():
    return secrets.token_hex(32)


def csrf_assinatura(chave, nonce, token=''):
    return hmac.new(chave, b'csrf-v1\0' + nonce.encode('ascii') + b'\0' + token.encode('ascii'), hashlib.sha256).hexdigest()
