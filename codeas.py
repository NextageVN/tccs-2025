import tkinter as tk #importa biblioteca de interface gráfica e a apelida de tk, podia ser qualquer apelido
import qrcode #importa funcionalidades de qrcode

def gerar(): #cria uma função chamada gerar
    text = entry.get() #adiciona a entrada do usuario (url) em text (varivael)
    if text: #só gera o qrcode se texto não estiver vazio
        qr = qrcode.QRCode(version = 1, box_size = 10, border = 5) 
        #cria uma variável chamada 'qr' e armazena um qrcode nela 
        qr.add_data(text) #pega o qr code gerado e adiciona o input do usuário (url)
        qr.make(fit=True) #o qrcode suporta todos os dados
        #AS DEFINIÇÕES TÉCNICAS ESTÃO PRONTAS 

        img = qr.make_image(fill = "black", back_color = "white") 
        #armazena uma imagem do qrcode atualizado na variável img 
        #a função make_image() pede por parametro as CORES predominantes do qrcode
        img.save("qrcode.png") 
        #pega a imagem salva na variável img e a salva com o nome qrcode.png 
        #PODE TER QUALQUER NOME, contanto que tenha extensão de imagem (png, jpeg...)
        
        #Fim da função :)

root = tk.Tk() #gerei uma janela padrão e a armazenei em root 
root.title("TCC Vinícius") #pega a janela já gerada e insere um titulo
entry = tk.Entry(root, width = 50) #abre uma interface interativa na janela principal e define que ela suportará no maximo 50 caracteres
entry.pack(pady = 10) #pegar a minha janela de input e mostrar na interface com uma margem interna de 10 pixels 

button = tk.Button(root, text = "Gerar QR Code", command = gerar)
#crio uma variável chamada "button" e armazeno um botao
#gráfico nele com a biblioteca tk + função Button()
#Por parametro, informo que ele será criado na root (janela principal)
#Exibo um texto dentro do botão (para o usuário se guiar) e 
#atribuo um comando, que será o que vai acontecer quando o botão ser clicado
#ao ser clicado, ele vai chamar a função gerar(), que foi definida lá em cima
button.pack(pady = 10) #exibe o botão com uma margem de 10px 

root.mainloop()

