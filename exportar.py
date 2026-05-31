from disciplina import listar_disciplinas
from aluno import listar_alunos
from nota import listar_notas


def exportar_txt():

    disciplinas = listar_disciplinas()
    alunos = listar_alunos()
    notas = listar_notas()

    arquivo = open("relatorio_sistema.txt", "w", encoding="utf-8")

    arquivo.write("RELATÓRIO DO SISTEMA ESCOLAR\n")
    arquivo.write("============================\n\n")

    arquivo.write("DISCIPLINAS\n")
    arquivo.write("-----------\n")

    for disciplina in disciplinas:
        arquivo.write(f"ID: {disciplina[0]} | Nome: {disciplina[1]}\n")

    arquivo.write("\nALUNOS\n")
    arquivo.write("------\n")

    for aluno in alunos:
        arquivo.write(f"ID: {aluno[0]} | Nome: {aluno[1]} | Matrícula: {aluno[2]}\n")

    arquivo.write("\nNOTAS\n")
    arquivo.write("-----\n")

    for nota in notas:
        arquivo.write(f"ID: {nota[0]} | Aluno: {nota[1]} | Disciplina: {nota[2]} | Nota: {nota[3]}\n")

    arquivo.close()