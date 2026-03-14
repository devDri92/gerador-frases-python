# Importa a classe Flask e a função render_template
# Flask cria o servidor web
# render_template permite enviar dados do Python para o HTML
from flask import Flask, render_template

# Importa a biblioteca random para escolher uma frase aleatória
import random

# Cria a aplicação Flask
# __name__ indica ao Flask onde o projeto está
app = Flask(__name__)

# Lista com várias frases motivacionais
# O Python vai escolher uma delas aleatoriamente
frases = [
    "Nunca desista dos seus sonhos.",
    "Cada dia é uma nova oportunidade.",
    "O sucesso vem com a prática.",
    "Pequenos passos levam a grandes conquistas.",
    "Aprender programação é um investimento no futuro."
]

# Define a rota principal do site
# "/" significa página inicial
@app.route("/")

# Função que será executada quando alguém acessar o site
def home():

    # Escolhe uma frase aleatória da lista
    frase = random.choice(frases)

    # Envia a frase para o arquivo HTML
    # O HTML recebe a variável chamada "frase"
    return render_template("index.html", frase=frase)

# Inicia o servidor do Flask
# debug=True permite atualizar automaticamente quando salvar alterações
app.run(debug=True)