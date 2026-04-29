import random
import time
import os

print(r"""
   ____        _____  _____
  /___ \/\ /\  \_   \/ _  /
 //  / / / \ \  / /\/\// / 
/ \_/ /\ \_/ /\/ /_   / //\
\___,_\ \___/\____/  /____/
                           
""")

NOME = input("Digite seu nome: ")
TITULO = "Iniciante"
FASE = 0
ROUND = 0
RESPOSTA_ACERTAS = 0 

print(" ")
BEM_VINDO = print("Bem vindo,", NOME)

TITULO = "Iniciante"
FASE = 0

QUIZ = print(r"""

Para iniciar o quiz, digite o número correspondente ao tema desejado.
1. ESPORTES
2. MATEMÁTICA
3. CONHECIMENTOS GERAIS
      """)

TEMA = input(" ")
if TEMA == "1":
    print("Esportes")
    FASE = FASE + 1
elif TEMA == "2":
    print("Matemática")
    FASE = FASE + 2
elif TEMA == "3":
    print("Conhecimentos Gerais")
    FASE = FASE + 3
else:
    print("Comando inválido, tente novamente")

########### GERAL ##########

if FASE == 3:
    os.system('cls||clear')
    print(r"""
   ___   __  __    _      __  
  / _ \ /__\/__\  /_\    / /  
 / /_\//_\ / \// //_\\  / /   
/ /_\\//__/ _  \/  _  \/ /___ 
\____/\__/\/ \_/\_/ \_/\____/ 
                              
                                                                                                  
""")
    print("Prepare-se! O quiz de Conhecimentos Gerais começa em...")
    time.sleep(1)
    print("3")
    time.sleep(1)
    print("2")
    time.sleep(1)
    print("1")
    time.sleep(1)

########### MATEMATICA ##########

if FASE == 2:
    os.system('cls||clear')
    print(r"""
           _   _____  __          _   __________  ___   _   
  /\/\    /_\ /__   \/__\/\/\    /_\ /__   \_   \/ __\ /_\  
 /    \  //_\\  / /\/_\ /    \  //_\\  / /\// /\/ /   //_\\ 
/ /\/\ \/  _  \/ / //__/ /\/\ \/  _  \/ //\/ /_/ /___/  _  \
\/    \/\_/ \_/\/  \__/\/    \/\_/ \_/\/ \____/\____/\_/ \_/
                                                                                                  
""")
    print("Prepare-se! O quiz de Matemática começa em...")
    time.sleep(1)
    print("3")
    time.sleep(1)
    print("2")
    time.sleep(1)
    print("1")
    time.sleep(1)

########### ESPORTE ##########

if FASE == 1:
    os.system('cls||clear')
    print(r"""
   __  __    ___  ___  __  _____  __  __    
  /__\/ _\  / _ \/___\/__\/__   \/__\/ _\   
 /_\  \ \  / /_)//  // \//  / /\/_\  \ \    
//__  _\ \/ ___/ \_// _  \ / / //__  _\ \   
\__/  \__/\/   \___/\/ \_/ \/  \__/  \__/   
                                            
""")
    print("Prepare-se! O quiz de Esportes começa em...")
    time.sleep(1)
    print("3")
    time.sleep(1)
    print("2")
    time.sleep(1)
    print("1")
    time.sleep(1)

    os.system('cls||clear')
    print(r"""
1. Quantas copas do mundo tem o Brasil? (FÁCIL)
          
          a) 2
          b) 3
          c) 4
          d) 5

""")
    RESPOSTA = input('Digite sua resposta (Apenas a letra): ')
    if RESPOSTA == "d":
        print("Você acertou! +1 ponto")
        ROUND = ROUND + 1
        RESPOSTA_ACERTAS + 1
    else:
        print("Você errou...")
        ROUND = ROUND + 1



if ROUND == 1:
    time.sleep(1)
    os.system('cls||clear')
    print(r"""
2. Qual o maior vencedor piloto de Fórmula 1 do Brasil? (FÁCIL)
          
          a) Ayrton Senna
          b) Nelson Piquet
          c) Rubens Barrichello
          d) Felipe Massa

""")
    RESPOSTA = input('Digite sua resposta (Apenas a letra): ')
    if RESPOSTA == "a":
        print("Você acertou! + 1 ponto")
        ROUND = ROUND + 1
        RESPOSTA_ACERTAS + 1
    else:
        print("Você errou...")
        ROUND = ROUND + 1


if ROUND == 2:
    time.sleep(1)
    os.system('cls||clear')
    print(r"""
3.  Quais os principais objetos utilizados em uma partida de Tênis de Mesa (ping pong) (FÁCIL)
          
          a) Mesa, Tacos, bola e rede
          b) Mesa, rede, raquetes e bola
          c) Cesta, dardo, luvas e capacete 
          d) Chuteiras, bola, cesta e rede

""")
    RESPOSTA = input('Digite sua resposta (Apenas a letra): ')
    if RESPOSTA == "b":
        print("Você acertou! + 1 ponto")
        ROUND = ROUND + 1
        RESPOSTA_ACERTAS + 1
    else:
        print("Você errou...")
        ROUND = ROUND + 1

if ROUND == 3:
    time.sleep(1)
    os.system('cls||clear')
    print(r"""
4.  Que esporte o Atleta Usain Bolt praticava (FÁCIL)
          
          a) Tênis de mesa
          b) Futebol
          c) Atletismo
          d) Basquete

""")
    RESPOSTA = input('Digite sua resposta (Apenas a letra): ')
    if RESPOSTA == "c":
        print("Você acertou! + 1 ponto")
        ROUND = ROUND + 1
        RESPOSTA_ACERTAS + 1
    else:
        print("Você errou...")
        ROUND = ROUND + 1