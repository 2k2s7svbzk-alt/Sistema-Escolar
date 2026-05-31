from banco import conectar


def inserir_nota(aluno, disciplina, nota):

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    INSERT INTO nota (aluno, disciplina, nota)
    VALUES (?, ?, ?)
    """, (aluno, disciplina, nota))

    banco.commit()

    banco.close()


def listar_notas():

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    SELECT * FROM nota
    """)

    notas = cursor.fetchall()

    banco.close()

    return notas


def alterar_nota(id, novo_aluno, nova_disciplina, nova_nota):

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    UPDATE nota
    SET aluno = ?, disciplina = ?, nota = ?
    WHERE id = ?
    """, (novo_aluno, nova_disciplina, nova_nota, id))

    banco.commit()

    banco.close()


def excluir_nota(id):

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    DELETE FROM nota
    WHERE id = ?
    """, (id,))

    banco.commit()

    banco.close()