from argon2 import PasswordHasher
from argon2.low_level import Type


def criar_hasher(memoria=65536, iteracoes=2):
    return PasswordHasher(
        time_cost=iteracoes,
        memory_cost=memoria,
        parallelism=1,
        type=Type.ID
    )


def gerar_hash(hasher, senha):
    return hasher.hash(senha)


def verificar_senha(hasher, hash_salvo, senha):
    from argon2.exceptions import VerifyMismatchError

    try:
        return hasher.verify(hash_salvo, senha)
    except VerifyMismatchError:
        return False
