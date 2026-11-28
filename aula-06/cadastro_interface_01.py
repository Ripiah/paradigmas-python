import tkinter as tk
from tkinter import ttk
import sqlite3

banco = sqlite3.connect("pessoas.db")
banco.execute(
    """CREATE TABLE IF NOT EXISTS pessoas(
    codigo INTEGER PRIMARY KEY,
    nome TEXT,
    estado_civil TEXT
    )"""
)
banco.commit()

def salvar():
    banco.execute("INSERT INTO pessoas VALUES (?, ?, ?)", (codigo.get(), nome.get(), estado.get()))
    banco.commit()
    codigo.delete(0, tk.END)
    nome.delete(0, tk.END)
    estado.set("Solteiro(a)")

def listar():
    lista.delete(0, tk.END)
    for pessoa in banco.execute("SELECT * FROM pessoas"):
        lista.insert(tk.END, pessoa)

janela = tk.Tk()
janela.title("Cadastro de Pessoas")
janela.geometry("400x350")

tk.Label(janela, text="Código").pack()
codigo = tk.Entry(janela)
codigo.pack()

tk.Label(janela, text="Nome").pack()
nome = tk.Entry(janela)
nome.pack()

tk.Label(janela, text="Estado Civil").pack()
estado = ttk.Combobox(janela, values=["Solteiro(a)", "Casado(a)", "Divorciado(a)", "Viúvo(a)"], state="readonly")
estado.pack()
estado.set("Solteiro(a)")

tk.Button(janela, text="Salvar", command=salvar).pack(pady=5)
tk.Button(janela, text="Listar", command=listar).pack(pady=5)

lista = tk.Listbox(janela, width=50)
lista.pack()

janela.mainloop()
banco.close()
