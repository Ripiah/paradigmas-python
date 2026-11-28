import tkinter as tk
from tkinter import messagebox

class Aluno:
    def __init__(self, matricula, nome, nota):
        self.matricula = matricula
        self.nome = nome
        self.nota = nota

    def situacao(self):
        if self.nota >= 6:
            return "Aprovado"
        elif self.nota >= 4:
            return "Prova Final"
        else:
            return "Reprovado"

alunos = []

def cadastrar():
    try:
        matricula = int(entrada_matricula.get())
        nome = entrada_nome.get()
        nota = float(entrada_nota.get())

        aluno = Aluno(matricula, nome, nota)
        alunos.append(aluno)

        messagebox.showinfo("Cadastro", "Aluno cadastrado!")

        entrada_matricula.delete(0, tk.END)
        entrada_nome.delete(0, tk.END)
        entrada_nota.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Erro", "Matrícula e nota devem ser numéricas!")

def listar():
    area_texto.delete("1.0", tk.END)

    for aluno in alunos:
        area_texto.insert(
            tk.END,
            f"Matrícula: {aluno.matricula}\n"
            f"Nome: {aluno.nome}\n"
            f"Nota: {aluno.nota}\n"
            f"Situação: {aluno.situacao()}\n"
            "-------------------------\n"
        )

janela = tk.Tk()
janela.title("Cadastro de Alunos")
janela.geometry("400x450")

tk.Label(janela, text="Matrícula").pack()
entrada_matricula = tk.Entry(janela)
entrada_matricula.pack()

tk.Label(janela, text="Nome").pack()
entrada_nome = tk.Entry(janela)
entrada_nome.pack()

tk.Label(janela, text="Nota").pack()
entrada_nota = tk.Entry(janela)
entrada_nota.pack()

tk.Button(
    janela,
    text="CADASTRAR",
    command=cadastrar
).pack(pady=10)

tk.Button(
    janela,
    text="LISTAR",
    command=listar
).pack()

area_texto = tk.Text(janela, width=40, height=12)
area_texto.pack(pady=15)

janela.mainloop()
