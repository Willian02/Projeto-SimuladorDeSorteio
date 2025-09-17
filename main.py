import os
import random

# Abre o arquivo de lista no modo leitura
with open("lista.txt", "r") as lista:
    # Carrega todas as linhas em memória
    linhas = lista.readlines()
    # Escolhe uma linha aleatória e remove quebras de linha/espacos
    sorteado = random.choice(linhas).strip()
    # Exibe o resultado formatado
    print(f"O sorteado foi {sorteado}")