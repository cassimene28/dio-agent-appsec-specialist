#!/usr/bin/env python3
"""
Exemplo Educacional de Autenticação Segura (Mitigação de SQL Injection - CWE-89)
--------------------------------------------------------------------------------
Demonstra a correção recomendada em análises de AppSec: uso de consultas SQL
parametrizadas (Prepared Statements) com sqlite3 + hash de senha com PBKDF2,
evitando a concatenação direta de entradas do usuário na query SQL.
"""

import hashlib
import hmac
import sqlite3


def gerar_hash_senha(senha: str, salt: bytes) -> bytes:
    """Deriva um hash seguro da senha usando PBKDF2-HMAC-SHA256."""
    return hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 100_000)


def inicializar_banco() -> sqlite3.Connection:
    """Cria um banco em memória apenas para demonstração local."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            salt BLOB NOT NULL,
            senha_hash BLOB NOT NULL
        )
        """
    )
    salt_demo = b"salt_fixo_apenas_para_demo_local"
    hash_demo = gerar_hash_senha("SenhaForte#2026", salt_demo)
    cursor.execute(
        "INSERT INTO usuarios (username, salt, senha_hash) VALUES (?, ?, ?)",
        ("analista_appsec", salt_demo, hash_demo),
    )
    conn.commit()
    return conn


def autenticar_seguro(conn: sqlite3.Connection, username: str, senha: str) -> bool:
    """
    Autentica o usuário utilizando consulta parametrizada (placeholders '?').
    Os parâmetros são tratados estritamente como dados pelo driver SQLite,
    mitigando SQL Injection (CWE-89 / MITRE ATT&CK T1190).
    """
    cursor = conn.cursor()
    cursor.execute(
        "SELECT salt, senha_hash FROM usuarios WHERE username = ?",
        (username,),
    )
    registro = cursor.fetchone()
    if not registro:
        return False

    salt, senha_hash_esperado = registro
    senha_hash_informado = gerar_hash_senha(senha, salt)
    return hmac.compare_digest(senha_hash_informado, senha_hash_esperado)


if __name__ == "__main__":
    conexao = inicializar_banco()
    print("Login válido:", autenticar_seguro(conexao, "analista_appsec", "SenhaForte#2026"))
    print("Login inválido:", autenticar_seguro(conexao, "analista_appsec", "senha_errada"))
    conexao.close()
