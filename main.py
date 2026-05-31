import tkinter as tk

import aluno
import aluno
from banco import conectar, criar_tabelas

from disciplina import inserir_disciplina
from disciplina import listar_disciplinas
from disciplina import excluir_disciplina
from disciplina import alterar_disciplina

from aluno import inserir_aluno
from aluno import listar_alunos
from aluno import alterar_aluno
from aluno import excluir_aluno

import disciplina
from nota import inserir_nota
from nota import listar_notas
from nota import alterar_nota
from nota import excluir_nota
import nota

from exportar import exportar_txt


criar_tabelas()

def cadastrar_disciplina():

    nome = campo_nome.get()

    inserir_disciplina(nome)

    campo_nome.delete(0, tk.END)
    atualizar_lista()

def atualizar_lista():

    lista.delete(0, tk.END)

    disciplinas = listar_disciplinas()

    for disciplina in disciplinas:

        lista.insert(tk.END, f"{disciplina[0]} - {disciplina[1]}")

def excluir_item():

    item_selecionado = lista.curselection()

    if item_selecionado:

        item = lista.get(item_selecionado)

        id_disciplina = item.split(" - ")[0]

        excluir_disciplina(id_disciplina)

        atualizar_lista()  
def alterar_item():

    item_selecionado = lista.curselection()

    if item_selecionado:

        item = lista.get(item_selecionado)

        id_disciplina = item.split(" - ")[0]

        novo_nome = campo_nome.get()

        alterar_disciplina(id_disciplina, novo_nome)

        campo_nome.delete(0, tk.END)

        atualizar_lista()
def selecionar_item(evento):

    item_selecionado = lista.curselection()

    if item_selecionado:

        item = lista.get(item_selecionado)

        nome_disciplina = item.split(" - ")[1]

        campo_nome.delete(0, tk.END)

        campo_nome.insert(0, nome_disciplina)
def abrir_alunos():
    aluno_selecionado = tk.StringVar()

    def atualizar_lista_alunos():

        lista_alunos.delete(0, tk.END)

        alunos = listar_alunos()

        for aluno in alunos:

            lista_alunos.insert(
                tk.END,
                f"{aluno[0]} - {aluno[1]} - {aluno[2]}"
            )


    def cadastrar_aluno():

        nome = campo_nome_aluno.get()

        matricula = campo_matricula.get()

        if not nome.replace(" ", "").isalpha():

            print("Nome inválido")

            return

        if not matricula.isdigit():

            print("Matrícula inválida")

            return

        inserir_aluno(nome, matricula)

        campo_nome_aluno.delete(0, tk.END)

        campo_matricula.delete(0, tk.END)

        print("Aluno cadastrado com sucesso")

        atualizar_lista_alunos()


    def selecionar_aluno(evento):

        item_selecionado = lista_alunos.curselection()

        if item_selecionado:

            item = lista_alunos.get(item_selecionado)

            partes = item.split(" - ")
            aluno_selecionado.set(partes[0])

            campo_nome_aluno.delete(0, tk.END)

            campo_nome_aluno.insert(0, partes[1])

            campo_matricula.delete(0, tk.END)

            campo_matricula.insert(0, partes[2])


    def alterar_aluno_interface():

            id_aluno = aluno_selecionado.get()

            novo_nome = campo_nome_aluno.get()

            nova_matricula = campo_matricula.get()

            if  id_aluno != "":

             alterar_aluno(id_aluno, novo_nome, nova_matricula)

             campo_nome_aluno.delete(0, tk.END)

             campo_matricula.delete(0, tk.END)

             aluno_selecionado.set("")

             atualizar_lista_alunos()

             print("Aluno alterado com sucesso")

    def excluir_aluno_interface():

        item_selecionado = lista_alunos.curselection()

        if item_selecionado:

            item = lista_alunos.get(item_selecionado)

            id_aluno = item.split(" - ")[0]

            excluir_aluno(id_aluno)

            campo_nome_aluno.delete(0, tk.END)

            campo_matricula.delete(0, tk.END)

            atualizar_lista_alunos()

            print("Aluno excluído com sucesso")


    janela_alunos = tk.Toplevel()

    janela_alunos.title("Cadastro de Alunos")

    janela_alunos.geometry("500x550")


    titulo_aluno = tk.Label(
        janela_alunos,
        text="CADASTRO DE ALUNOS",
        font=("Arial", 18)
    )

    titulo_aluno.pack(pady=20)


    texto_nome = tk.Label(
        janela_alunos,
        text="Nome do aluno:",
        font=("Arial", 12)
    )

    texto_nome.pack()


    campo_nome_aluno = tk.Entry(
        janela_alunos,
        font=("Arial", 12),
        width=35
    )

    campo_nome_aluno.pack(pady=5)


    texto_matricula = tk.Label(
        janela_alunos,
        text="Matrícula:",
        font=("Arial", 12)
    )

    texto_matricula.pack()


    campo_matricula = tk.Entry(
        janela_alunos,
        font=("Arial", 12),
        width=35
    )

    campo_matricula.pack(pady=5)


    botao_cadastrar_aluno = tk.Button(
        janela_alunos,
        text="Cadastrar",
        font=("Arial", 12),
        width=15,
        command=cadastrar_aluno
    )

    botao_cadastrar_aluno.pack(pady=5)


    botao_alterar_aluno = tk.Button(
        janela_alunos,
        text="Alterar",
        font=("Arial", 12),
        width=15,
        command=alterar_aluno_interface
    )

    botao_alterar_aluno.pack(pady=5)


    botao_excluir_aluno = tk.Button(
        janela_alunos,
        text="Excluir",
        font=("Arial", 12),
        width=15,
        command=excluir_aluno_interface
    )

    botao_excluir_aluno.pack(pady=5)
    
    botao_nota = tk.Button(
        janela_alunos,
        text="Notas",
        font=("Arial", 12),
        width=15,
        command=abrir_notas
    )
    botao_nota.pack(pady=10)
   
    lista_alunos = tk.Listbox(
        janela_alunos,
        width=45,
        height=10,
        font=("Arial", 12)
    )
    lista_alunos.pack(pady=20)

    lista_alunos.bind("<<ListboxSelect>>", selecionar_aluno)

    atualizar_lista_alunos()
def abrir_notas():
    
    nota_selecionada = tk.StringVar()
    
    janela_notas = tk.Toplevel()

    janela_notas.title("Cadastro de Notas")

    janela_notas.geometry("600x500")
    
    def cadastrar_nota():

        aluno = campo_aluno_nota.get()

        disciplina = campo_disciplina_nota.get()

        valor_nota = campo_nota.get()

        if aluno == "" or disciplina == "" or valor_nota == "":

            print("Preencha todos os campos")

            return

        try:

            valor_nota = float(valor_nota)

        except:

            print("Digite uma nota válida")

            return

        inserir_nota(aluno, disciplina, valor_nota)

        campo_aluno_nota.delete(0, tk.END)

        campo_disciplina_nota.delete(0, tk.END)

        campo_nota.delete(0, tk.END)

        print("Nota cadastrada com sucesso")
        atualizar_lista_notas()
    
    def atualizar_lista_notas():

        lista_notas.delete(0, tk.END)

        notas = listar_notas()

        for nota in notas:

            lista_notas.insert(
                tk.END,
                f"{nota[0]} - {nota[1]} - {nota[2]} - {nota[3]}"
            )
              
    def selecionar_nota(evento):

        item_selecionado = lista_notas.curselection()

        if item_selecionado:

            item = lista_notas.get(item_selecionado)

            partes = item.split(" - ")
            
            nota_selecionada.set(partes[0])

            campo_aluno_nota.delete(0, tk.END)
            campo_aluno_nota.insert(0, partes[1])

            campo_disciplina_nota.delete(0, tk.END)
            campo_disciplina_nota.insert(0, partes[2])

            campo_nota.delete(0, tk.END)
            campo_nota.insert(0, partes[3])
    def alterar_nota_interface():

        id_nota = nota_selecionada.get()

        aluno = campo_aluno_nota.get()

        disciplina = campo_disciplina_nota.get()

        valor_nota = campo_nota.get()

        if id_nota != "":

            alterar_nota(
                id_nota,
                aluno,
                disciplina,
                valor_nota
            )

            campo_aluno_nota.delete(0, tk.END)

            campo_disciplina_nota.delete(0, tk.END)

            campo_nota.delete(0, tk.END)

            nota_selecionada.set("")

            atualizar_lista_notas()

            print("Nota alterada com sucesso")
    def excluir_nota_interface():

        id_nota = nota_selecionada.get()

        if id_nota != "":

            excluir_nota(id_nota)

            campo_aluno_nota.delete(0, tk.END)

            campo_disciplina_nota.delete(0, tk.END)

            campo_nota.delete(0, tk.END)

            nota_selecionada.set("")

            atualizar_lista_notas()

            print("Nota excluída com sucesso")                              
    
    titulo_nota = tk.Label(
        janela_notas,
        text="CADASTRO DE NOTAS",
        font=("Arial", 18)
    )

    titulo_nota.pack(pady=20)
    
    texto_aluno = tk.Label(
        janela_notas,
        text="Aluno:",
        font=("Arial", 12)
    )

    texto_aluno.pack()

    campo_aluno_nota = tk.Entry(
        janela_notas,
        font=("Arial", 12),
        width=35
    )

    campo_aluno_nota.pack(pady=5)


    texto_disciplina = tk.Label(
        janela_notas,
        text="Disciplina:",
        font=("Arial", 12)
    )

    texto_disciplina.pack()

    campo_disciplina_nota = tk.Entry(
        janela_notas,
        font=("Arial", 12),
        width=35
    )

    campo_disciplina_nota.pack(pady=5)


    texto_nota = tk.Label(
        janela_notas,
        text="Nota:",
        font=("Arial", 12)
    )

    texto_nota.pack()

    campo_nota = tk.Entry(
        janela_notas,
        font=("Arial", 12),
        width=35
    )

    campo_nota.pack(pady=5)
    
    botao_cadastrar_nota = tk.Button(
        janela_notas,
        text="Cadastrar",
        font=("Arial", 12),
        width=15,
        command=cadastrar_nota
    )

    botao_cadastrar_nota.pack(pady=10)
    
    botao_alterar_nota = tk.Button(
        janela_notas,
        text="Alterar",
        font=("Arial", 12),
        width=15,
        command=alterar_nota_interface
    )

    botao_alterar_nota.pack(pady=5)
    
    botao_excluir_nota = tk.Button(
        janela_notas,
        text="Excluir",
        font=("Arial", 12),
        width=15,
        command=excluir_nota_interface
    )

    botao_excluir_nota.pack(pady=5)
    
    lista_notas = tk.Listbox(
        janela_notas,
        width=55,
        height=10,
        font=("Arial", 12)
    )

    lista_notas.pack(pady=20)
    
    lista_notas.bind("<<ListboxSelect>>", selecionar_nota)

    atualizar_lista_notas()

janela = tk.Tk()

janela.title("Sistema Escolar")

janela.geometry("500x550")


titulo = tk.Label(
    janela,
    text="SISTEMA ESCOLAR",
    font=("Arial", 20)
)

titulo.pack(pady=20)


texto_disciplina = tk.Label(
    janela,
    text="Nome da disciplina:",
    font=("Arial", 14)
)

texto_disciplina.pack()


campo_nome = tk.Entry(
    janela,
    font=("Arial", 14),
    width=30
)

campo_nome.pack(pady=10)


frame_botoes = tk.Frame(janela)

frame_botoes.pack(pady=10)

botao_cadastrar = tk.Button(
    frame_botoes,
    text="Cadastrar",
    font=("Arial", 12),
    width=12,
    command=cadastrar_disciplina
)

botao_cadastrar.grid(row=0, column=0, padx=5)


botao_alterar = tk.Button(
    frame_botoes,
    text="Alterar",
    font=("Arial", 12),
    width=12,
    command=alterar_item
)

botao_alterar.grid(row=0, column=1, padx=5)


botao_excluir = tk.Button(
    frame_botoes,
    text="Excluir",
    font=("Arial", 12),
    width=12,
    command=excluir_item
)

botao_excluir.grid(row=0, column=2, padx=5)

botao_aluno = tk.Button(
    janela,
    text="Alunos",
    font=("Arial", 12),
    width=15,
    command=abrir_alunos
)
botao_aluno.pack(pady=10)

botao_nota = tk.Button(
    janela,
    text="Notas",
    font=("Arial", 12),
    width=15,
    command=abrir_notas
)

botao_nota.pack(pady=10)
botao_exportar = tk.Button(
    janela,
    text="Exportar TXT",
    font=("Arial", 12),
    width=15,
    command=exportar_txt
)

botao_exportar.pack(pady=10)

 

lista = tk.Listbox(
    janela,
    width=40,
    height=10,
    font=("Arial", 12)
)

lista.pack(pady=20)
lista.bind("<<ListboxSelect>>", selecionar_item)

atualizar_lista()
lista.bind("<<ListboxSelect>>", selecionar_item)
 
janela.mainloop()