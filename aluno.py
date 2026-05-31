from banco import conectar


def inserir_aluno(nome, matricula):

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    INSERT INTO aluno (nome, matricula)
    VALUES (?, ?)
    """, (nome, matricula))

    banco.commit()

    banco.close()


def listar_alunos():

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    SELECT * FROM aluno
    """)

    alunos = cursor.fetchall()

    banco.close()

    return alunos


def alterar_aluno(id, novo_nome, nova_matricula):

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    UPDATE aluno
    SET nome = ?, matricula = ?
    WHERE id = ?
    """, (novo_nome, nova_matricula, id))

    banco.commit()

    banco.close()


def excluir_aluno(id):

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    DELETE FROM aluno
    WHERE id = ?
    """, (id,))

    banco.commit()

    banco.close()