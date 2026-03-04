# importaçoes
from tkinter import *
from tkinter import ttk

# cores
cor1 = '#3b3b3b' #preto
cor2 = '#feffff' #branco
cor3 = '#38476b' #azul
cor4 = '#ECEFF1' #cinzento
cor5 = '#FFAB40' #laranja



janela = Tk()
janela.title("Calculadora")
janela.geometry("235x300")
janela.config(bg=cor1)

# criar os frames
frame_tela = Frame(janela, width=235, height=50, bg=cor3)
frame_tela.grid(row=0, column=0)

frame_botoes = Frame(janela, width=235, height=268)
frame_botoes.grid(row=1, column=0)

# criar label
valor_texto=StringVar()
app_label = Label(frame_tela, textvariable=valor_texto, width=18, height=2, padx=14, relief=FLAT, anchor="e", justify=RIGHT, font=('Ivy 19 '), bg=cor3, fg=cor2)
app_label.place(x=0, y=0)

todos_valores = ''

#criar função para guardar cliques
def entrar_valor(event):

    global todos_valores
    todos_valores = todos_valores + str(event)

    # passar resultado para tela
    valor_texto.set(todos_valores)

# função para calcular
def calcular():
    global todos_valores
    
    try:
        resultado = eval(todos_valores)
        
        # guardar o resultado para próxima operação
        todos_valores = str(resultado)
        
        valor_texto.set(todos_valores)
        
    except:
        valor_texto.set("Erro")
        todos_valores = ""

#função limpar tela
def limpar_tela():
    global todos_valores
    todos_valores = ''
    valor_texto.set('')


# configurar estilo para os botoes
style = ttk.Style()
style.theme_use("clam")  # MUITO IMPORTANTE no Mac

# estilo botão cinzento
style.configure("Cinza.TButton",
                background=cor4,
                foreground=cor1,
                padding=15,
                anchor="center",
                font=('Ivy 13 bold'))

style.map("Cinza.TButton",
          background=[("active", "#d0d4d8"),
                      ("pressed", "#242526")])

# estilo botão laranja
style.configure("Laranja.TButton",
                background=cor5,
                foreground=cor2,
                padding=15,
                anchor="center",
                font=('Ivy 13 bold'))

style.map("Laranja.TButton",
          background=[("active", "#fa640c"),
                      ("pressed", "#592100")])

# criar os botoes
b_1 = ttk.Button(frame_botoes, command=limpar_tela, text="C", width=10, style="Cinza.TButton")
b_1.place(x=0, y=0)
b_2 = ttk.Button(frame_botoes, command=lambda:entrar_valor('%'), text="%", width=4, style="Cinza.TButton")
b_2.place(x=118, y=0)
b_3 = ttk.Button(frame_botoes, command=lambda:entrar_valor('/'), text="/", width=4, style="Laranja.TButton")
b_3.place(x=177, y=0)

b_4 = ttk.Button(frame_botoes, command=lambda:entrar_valor('7'), text="7", width=5, style="Cinza.TButton")
b_4.place(x=0, y=52)
b_5 = ttk.Button(frame_botoes, command=lambda:entrar_valor('8'), text="8", width=5, style="Cinza.TButton")
b_5.place(x=59, y=52)
b_6 = ttk.Button(frame_botoes, command=lambda:entrar_valor('9'), text="9", width=5, style="Cinza.TButton")
b_6.place(x=118, y=52)
b_7 = ttk.Button(frame_botoes, command=lambda:entrar_valor('*'), text="*", width=3, style="Laranja.TButton")
b_7.place(x=177, y=52)

b_8 = ttk.Button(frame_botoes, command=lambda:entrar_valor('4'), text="4", width=5, style="Cinza.TButton")
b_8.place(x=0, y=104)
b_9 = ttk.Button(frame_botoes, command=lambda:entrar_valor('5'), text="5", width=5, style="Cinza.TButton")
b_9.place(x=59, y=104)
b_10 = ttk.Button(frame_botoes, command=lambda:entrar_valor('6'), text="6", width=5, style="Cinza.TButton")
b_10.place(x=118, y=104)
b_11 = ttk.Button(frame_botoes, command=lambda:entrar_valor('-'), text="-", width=3, style="Laranja.TButton")
b_11.place(x=177, y=104)

b_12 = ttk.Button(frame_botoes, command=lambda:entrar_valor('1'), text="1", width=5, style="Cinza.TButton")
b_12.place(x=0, y=156)
b_13 = ttk.Button(frame_botoes, command=lambda:entrar_valor('2'), text="2", width=5, style="Cinza.TButton")
b_13.place(x=59, y=156)
b_14 = ttk.Button(frame_botoes, command=lambda:entrar_valor('3'), text="3", width=5, style="Cinza.TButton")
b_14.place(x=118, y=156)
b_15 = ttk.Button(frame_botoes, command=lambda:entrar_valor('+'), text="+", width=3, style="Laranja.TButton")
b_15.place(x=177, y=156)

b_16 = ttk.Button(frame_botoes, command=lambda:entrar_valor('0'), text="0", width=10, style="Cinza.TButton")
b_16.place(x=0, y=208)
b_17 = ttk.Button(frame_botoes, command=lambda:entrar_valor('.'), text=".", width=4, style="Cinza.TButton")
b_17.place(x=118, y=208)
b_18 = ttk.Button(frame_botoes, command=calcular, text="=", width=4, style="Laranja.TButton")
b_18.place(x=177, y=208)


janela.mainloop()