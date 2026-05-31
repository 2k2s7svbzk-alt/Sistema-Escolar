import tkinter as tk


def abrir_disciplina():

    janela_disciplina = tk.Toplevel()

    janela_disciplina.title("Cadastro de Disciplinas")

    janela_disciplina.geometry("400x300")

    texto = tk.Label(
        janela_disciplina,
        text="TELA DE DISCIPLINAS",
        font=("Arial", 16)
    )

    texto.pack(pady=20)
    campo_nome = tk.Entry(
    janela_disciplina,
    font=("Arial", 14),
    width=25
)