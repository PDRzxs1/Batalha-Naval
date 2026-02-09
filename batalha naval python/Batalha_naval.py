import random

# função para criar o tabuleiro

def criar_tabuleiro():
    tabulerio = []
    for i in range(5):
        linha = ["~"] * 5
        tabulerio.append(linha)
    return tabulerio

#função para mostrar o tabuleiro ao jogador

def mostrar_tabuleiro(tabuleiro):
    print("\n 0 1 2 3 4")
    for i, linha in enumerate (tabuleiro):
        print(i, " ".join(linha))


#função para poscicionar navios aleatoriamente

def posicionar_navios(tabuleiro):
    navios = 3
    while navios > 0:
        linha = random.randint(0, 4)
        coluna = random.randint(0, 4)

        if tabuleiro[linha][coluna ] == "~":
            tabuleiro[linha][coluna] == "N"
            navios -= 1


# função principal do jogo

def jogar():
    tabuleiro_jogador = criar_tabuleiro()
    tabuleiro_secreto = criar_tabuleiro()

    posicionar_navios(tabuleiro_secreto)

    tentativas = 10
    navios_restantes = 3
    
    print("BATALHA NAVAL")
    print("Tente afundar todos os navios!\n")

    while tentativas > 0 and navios_restantes > 0:
        mostrar_tabuleiro(tabuleiro_jogador)
        print(f"\nTentativas restantes: {tentativas}")
        print(f"Navios restantes: {navios_restantes}")
      
       
        try:
            linha = int(input("Digite a linha (0 a 4): "))
            coluna = int(input("Digite a coluna (0 a 4): "))

            if linha < 0 or linha > 4 or coluna < 0 or coluna > 4:
                print("Coordenadas fora do tabuleiro!")
                continue

            if tabuleiro_jogador[linha][coluna] != "~":
                print("Você já atirou nesta posição")
                continue

            if tabuleiro_secreto[linha][coluna] == "N":
               print("ACERTOU UM NAVIO!")
               tabuleiro_jogador[linha][coluna] = "X"
               navios_restantes -= 1
            else:
                print("Água!")
                tabuleiro_jogador[linha][coluna] = "O"

            tentativas -= 1

        except ValueError:
            print("Digite apenas números inteiros!")

    #Resultado final
    if navios_restantes == 0:
        print("\n Parabéns! Você destruiu todos os navios!")
    else:
        print("n\ Fim de jogo! Suas Tentativas acabaram.")

    print("\n Tabuleiro Final (com Navios):")
    mostrar_tabuleiro(tabuleiro_secreto)

    # Início do programa

jogar()               

    



