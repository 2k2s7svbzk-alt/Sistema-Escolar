import sqlite3


def conectar():

    banco = sqlite3.connect("escola.db")

    return banco


def criar_tabelas():

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS disciplina (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS aluno (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        matricula TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS nota (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        aluno TEXT NOT NULL,
        disciplina TEXT NOT NULL,
        nota REAL NOT NULL
    )
    """)

    banco.commit()

    banco.close()