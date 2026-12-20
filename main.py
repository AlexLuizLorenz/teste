import pygame
from pathlib import Path
from functions import funcAlterar
import json

# Inicializa o Pygame
pygame.init()

# Define as dimensões da janela
largura = 1000
altura = 600

# Cria a janela
tela = pygame.display.set_mode((largura, altura))

# Define o título da janela
pygame.display.set_caption("Visual Novel")

# Carrega o fundo
caminho_fundo = Path(__file__).parent / "src" / "tileset_1.png"
fundo = pygame.image.load(caminho_fundo)
fundo = pygame.transform.scale(fundo, (largura, altura))


#-----------------------------------------------------------------------------------------

def mapCenes():

    # Caminho do arquivo dados.json
    pathDadosJSON = Path(__file__).parent / "dados.json"

    # Abre e lê o arquivo dados.json
    with open(pathDadosJSON, "r", encoding="utf-8") as arquivoDadosJSON:
        dadosJSON = json.load(arquivoDadosJSON)

    # Recebe o número da cena atual
    cenaAtual = dadosJSON["cenaAtual"]

    # Caminho do arquivo JSON da cena atual
    caminhoCena = Path(__file__).parent / "cenas" / f"cena_{cenaAtual}.json"

    # Abre e lê o arquivo JSON da cena atual
    with open(caminhoCena, "r", encoding="utf-8") as arquivoCenas:
        dadosCena = json.load(arquivoCenas)

    # Verifica quantas partes existem na cena
    quantidadePartes = len(dadosCena)

    # Percorre todas as partes
    for i in range(1, quantidadePartes + 1):

        # Acessa a parte atual
        parteAtual = dadosCena[f"parte_{i}"]

        if "tileset" in parteAtual:
            print(parteAtual["tileset"])

        if "music" in parteAtual:
            print(parteAtual["music"])

        if "cinematic" in parteAtual:
            print(parteAtual["cinematic"])

        if "dialogo" in parteAtual:
            print(parteAtual["dialogo"])

        if "alterar" in parteAtual:
            funcAlterar(pathDadosJSON, dadosJSON,"cenaAtual",parteAtual["valor"])
       
        if "escolhas" in parteAtual:
            print(parteAtual["escolhas"])

mapCenes()

# Loop principal
executando = True
while executando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # Desenha o fundo
    tela.blit(fundo, (0, 0))

    #mapCenes()

    pygame.display.update()

# Encerra o Pygame
pygame.quit()