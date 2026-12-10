import sqlite3
from contextlib import closing


def conectar(caminho="/dados/usuarios.sqlite3"):
    conexao = sqlite3.connect(caminho)
    conexao.row_factory = sqlite3.Row
    return conexao


def inicializar(caminho="/dados/usuarios.sqlite3"):
    with closing(conectar(caminho)) as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY,
                nome TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                senha_hash TEXT NOT NULL,
                criado_em TEXT NOT NULL
            )
        """)
        conexao.commit()


def inserir_usuario(conexao, nome, email, senha_hash):
    email = email.strip().casefold()

    with conexao:
        cursor = conexao.execute(
            """
            INSERT INTO usuarios
                (nome, email, senha_hash, criado_em)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
            """,
            (nome, email, senha_hash)
        )

    return cursor.lastrowid


def buscar_por_email(conexao, email):
    email = email.strip().casefold()

    return conexao.execute(
        "SELECT * FROM usuarios WHERE email = ?",
        (email,)
    ).fetchone()
