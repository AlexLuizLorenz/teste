from pathlib import Path
import json
import os
import pygame

def funcAlterar(caminho, dados ,chave, valor):

    # Altera o valor da chave
    dados[chave] = valor

    # Salva as alterações no arquivo JSON
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)


def mudarMusica(nomeMusica):

    # Caminho do arquivo de música
    caminho_musica = Path(__file__).parent / "src" / nomeMusica

    # Carrega a nova música
    pygame.mixer.music.load(caminho_musica)

    # Define o volume
    pygame.mixer.music.set_volume(0.5)

    # Reproduz em loop infinito
    pygame.mixer.music.play(-1)

# Função responsável pelo quadrado clicável
def quadradoClicavel(tela):

    # Cores
    branco = (255, 255, 255)
    vermelho = (255, 0, 0)
    azul = (0, 0, 255)

    # Inicializa a cor apenas na primeira chamada
    if not hasattr(quadradoClicavel, "cor"):
        quadradoClicavel.cor = vermelho

    # Cria o quadrado no centro da tela
    quadrado = pygame.Rect(350, 250, 100, 100)

    # Verifica os eventos do mouse
    if pygame.mouse.get_pressed()[0]:

        # Verifica se o mouse está dentro do quadrado
        if quadrado.collidepoint(pygame.mouse.get_pos()):
            quadradoClicavel.cor = azul

    # Desenha o quadrado
    pygame.draw.rect(tela, quadradoClicavel.cor, quadrado)