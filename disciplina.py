from banco import conectar


def inserir_disciplina(nome):
    banco = conectar()
    cursor = banco.cursor()

    cursor.execute("""
    INSERT INTO disciplina (nome)
    VALUES (?)
    """, (nome,))

    banco.commit()
    banco.close()
   
def listar_disciplinas():

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    SELECT * FROM disciplina
    """)

    disciplinas = cursor.fetchall()

    banco.close()

    return disciplinas

def alterar_disciplina(id, novo_nome):

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    UPDATE disciplina
    SET nome = ?
    WHERE id = ?
    """, (novo_nome, id))

    banco.commit()

    banco.close()
   
def excluir_disciplina(id):

    banco = conectar()

    cursor = banco.cursor()

    cursor.execute("""
    DELETE FROM disciplina
    WHERE id = ?
    """, (id,))

    banco.commit()

    banco.close()