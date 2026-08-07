import requests
from bs4 import BeautifulSoup
import pandas as pd
requests.packages.urllib3.disable_warnings()

url = 'https://books.toscrape.com/'
requisicao = requests.get(url)
requisicao.encoding = 'utf-8'

extracao = BeautifulSoup(requisicao.text, 'html.parser')

contar_livros = 0
catalogo = []

# Percorre todos os artigos (livros)
for artigo in extracao.find_all('article', class_='product_pod'):
    
    livro = {}

    # Procura a tag <h3>
    for h3 in artigo.find_all("h3"):
        titulo = h3.find("a")["title"]
        livro['Título'] = titulo

        # Procura a tag <p class="price_color">
    for p in artigo.find_all("p", class_="price_color"):
        preco = p.get_text()
        livro['Preço'] = preco

    # Adiciona o livro ao catálogo
    catalogo.append(livro)

    # Conta o número de livros
    contar_livros +=1

# Exibir o catálogo
for livro in catalogo:
    print(livro)

# Exibe a quantidade de livros
print('Total livros:', contar_livros)
