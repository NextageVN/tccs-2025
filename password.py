import tkinter as tk
from tkinter import messagebox

senhas = []

def cadastrar_senha():
    nome_lugar = entry_lugar.get()
    login = entry_login.get()
    senha = entry_senha.get()

    if nome_lugar and login and senha:
        senhas.append((nome_lugar, login, senha))
        messagebox.showinfo("Sucesso", "Senha cadastrada com sucesso!")
        limpar_campos()
    else:
        messagebox.showwarning("Campos vazios", "Por favor, preencha todos os campos!")

def consultar_senhas():
    if senhas:
        texto = "\n".join([f"{lugar}: Login: {login}, Senha: {senha}" for lugar, login, senha in senhas])
        messagebox.showinfo("Senhas cadastradas", texto)
    else:
        messagebox.showinfo("Sem senhas", "Nenhuma senha cadastrada!")

def limpar_campos():
    entry_lugar.delete(0, tk.END)
    entry_login.delete(0, tk.END)
    entry_senha.delete(0, tk.END)

root = tk.Tk()
root.title("Lembrete de Senhas")

# 
label_lugar = tk.Label(root, text="senha a ser lembrada:")
label_lugar.pack()

entry_lugar = tk.Entry(root, width=30)
entry_lugar.pack()

label_login = tk.Label(root, text="Login:")
label_login.pack()

entry_login = tk.Entry(root, width=30)
entry_login.pack()

label_senha = tk.Label(root, text="Senha:")
label_senha.pack()

entry_senha = tk.Entry(root, width=30, show="*")
entry_senha.pack()


btn_cadastrar = tk.Button(root, text="Cadastrar Senha", command=cadastrar_senha)
btn_cadastrar.pack(pady=5)
btn_consultar = tk.Button(root, text="Consultar Senhas", command=consultar_senhas)
btn_consultar.pack(pady=5)

root.mainloop()

