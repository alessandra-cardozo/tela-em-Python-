import requests
from tkinter import *

# ==========================
# Função para buscar cotações
# ==========================
def pegar_cotacoes():
    try:
        requisicao = requests.get(
            "https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL",
            timeout=5
        )

        dados = requisicao.json()

        dolar = float(dados['USDBRL']['bid'])
        euro = float(dados['EURBRL']['bid'])
        btc = float(dados['BTCBRL']['bid'])

        texto_resposta.config(
            text=(
                f"Dólar: R$ {dolar:.2f}\n"
                f"Euro: R$ {euro:.2f}\n"
                f"Bitcoin: R$ {btc:,.2f}"
            )
        )

    except Exception as erro:
        texto_resposta.config(text="Erro ao buscar cotações")

# ==========================
# Atualização automática
# ==========================
def atualizar_automaticamente():
    pegar_cotacoes()
    janela.after(10000, atualizar_automaticamente)  # Atualiza a cada 10 segundos

# ==========================
# Interface
# ==========================
janela = Tk()
janela.title("Cotação Atual de Moedas - V2")
janela.geometry("350x250")
janela.resizable(False, False)
janela.configure(bg="#1e1e2f")

titulo = Label(
    janela,
    text="Cotação em Tempo Real",
    font=("Arial", 16, "bold"),
    bg="#1e1e2f",
    fg="white"
)
titulo.pack(pady=15)

botao = Button(
    janela,
    text="Atualizar Agora",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=15,
    pady=5,
    command=pegar_cotacoes
)
botao.pack(pady=10)

texto_resposta = Label(
    janela,
    text="Clique no botão ou aguarde atualização automática",
    font=("Arial", 12),
    bg="#1e1e2f",
    fg="white",
    justify="center"
)
texto_resposta.pack(pady=15)

# Inicia atualização automática
atualizar_automaticamente()

janela.mainloop()