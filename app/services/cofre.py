import json
import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def aad(uid, identificador, finalidade):
    return json.dumps(['vault-v1', uid, identificador, finalidade], separators=(',', ':')).encode('utf-8')


def cifrar(chave_mestra, uid, identificador, conteudo):
    dek = AESGCM.generate_key(bit_length=256)
    nonce = secrets.token_bytes(12)
    nonce_dek = secrets.token_bytes(12)
    dados = AESGCM(dek).encrypt(nonce, conteudo, aad(uid, identificador, 'arquivo'))
    envelope = AESGCM(chave_mestra).encrypt(nonce_dek, dek, aad(uid, identificador, 'dek'))
    return nonce, dados[:-16], dados[-16:], nonce_dek, envelope[:-16], envelope[-16:]


def decifrar(chave_mestra, registro):
    uid, identificador = registro['usuario_id'], registro['id']
    dek = AESGCM(chave_mestra).decrypt(registro['nonce_dek'], registro['dek_cifrada'] + registro['tag_dek'], aad(uid, identificador, 'dek'))
    return AESGCM(dek).decrypt(registro['nonce'], registro['cifrado'] + registro['tag'], aad(uid, identificador, 'arquivo'))
