import random
import time
import os

#  VARIÁVEIS 
NOME = ""
TITULO = "Iniciante"
FASE = 0
ROUND = 0
pontos = 0
resposta = ""

# TELA INICIAL
print(r"""
   ____        _____  _____
  /___ \/\ /\  \_   \/ _  /
 //  / / / \ \  / /\/\// /
/ \_/ /\ \_/ /\/ /_   / //\
\___,_\ \___/\____/  /____/
                                                                              
""")

NOME = input("Digite seu nome: ")
print("\nBem vindo,", NOME)

print(r"""
Para iniciar o quiz, digite o número correspondente ao tema desejado.
1. ESPORTES
2. MATEMÁTICA
3. CONHECIMENTOS GERAIS
""")

while True:
    TEMA = input("Escolha o tema: ")
    if TEMA == "1":
        FASE = 1
        break
    elif TEMA == "2":
        FASE = 2
        break
    elif TEMA == "3":
        FASE = 3
        break
    else:
        print("Comando inválido!")

#  GERAIS
if FASE == 3:
    os.system('cls||clear')
    print(r"""
   ___   __  __    _      __  
  / _ \ /__\/__\  /_\    / /  
 / /_\//_\ / \// //_\\  / /   
/ /_\\//__/ _  \/  _  \/ /___ 
\____/\__/\/ \_/\_/ \_/\____/ 
""")

    print("Prepare-se! O quiz de Conhecimentos Gerais vai começar em...")
    for x in ["3","2","1"]:
        print(x)
        time.sleep(1)

 # PERGUNTAS GERAIS
    perguntas_gerais = [
        # FÁCIL
        ("1. Quem foi a primeira pessoa a pisar na Lua? (FÁCIL)", "c",
         "a) Yuri Gagarin\nb) Michael Collins\nc) Neil Armstrong\nd) Buzz Aldrin"),

        ("2. Qual a montanha mais alta do mundo? (FÁCIL)", "b",
         "a) Mauna Kea\nb) Monte Everest\nc) K2\nd) Dhaulagiri"),

        ("3. Quanto tempo a Terra demora para dar uma volta completa em torno dela mesma? (FÁCIL)", "b",
         "a) 12 horas\nb) 24 horas\nc) 365 dias\nd) 12 horas"),

        ("4.  Qual o monumento famoso pela sua inclinação?? (FÁCIL)", "d",
         "a) Cristo Redentor\nb) Torre Eiffel\nc) Estátua da Liberdade\nd) Torre de Pisa"),

        ("5. Quem pintou Mona Lisa?? (FÁCIL)", "a",
         "a) Leonardo da Vinci\nb) Pablo Picasso\nc) Vincent van Gogh\nd) Michelangelo"),
        
        # MÉDIO
        ("6. Qual o nome popular do cloreto de sódio? (MÉDIO)", "b",
         "a) Água\nb) Sal de Cozinha\nc) Fermento\nd) Vinagre"),

        ("7. Qual é o maior oceano do planeta? (MÉDIO)", "d",
         "a) Ártico\nb) Atlântico\nc) Índico\nd) Pacífico"),

        ("8. Qual é o menor país do mundo? (MÉDIO)", "d",
         "a) Nauru\nb) Micronésia\nc) Mônaco\nd) Vaticano"),

        ("9. Qual é a capital da Austrália? (MÉDIO)", "a",
         "a) Canberra\nb) Sydney\nc) Melbourne\nd) Brisbane"),

        ("10. Quem escreveu o livro Dom Casmurro?? (MÉDIO)", "c",
         "a) Miguel de Cervantes\nb) José Saramago\nc) Machado de Assis\nd) Umberto Eco"),

        # DIFÍCIL
        ("11. Qual tratado encerrou oficialmente a Primeira Guerra Mundial? (DIFÍCIL)", "d",
         "a) Tratado de Utrecht\nb) Tratado de Paris\nc) Tratado de Tordesilhas\nd) Tratado de Versalhes"),

        ("12. Quem foi o primeiro imperador romano?  (DIFÍCIL)", "a",
         "a) César Augusto\nb) Tibério\nc) Júlio César\nd) Nero"),

        ("13. Qual civilização construiu a cidade de Machu Picchu? (DIFÍCIL)", "c",
         "a) Azteca\nb) Maia\nc) Inca\nd) Tolteca"),

        ("14. Qual foi o nome do evento econômico de 1929 que desencadeou uma crise global? (DIFÍCIL)", "b",
         "a) Crise do Petróleo\nb) Grande Depressão\nc) Plano Marshall \nd) Bolha das Tulipas"),

        ("15. Quem formulou a equação de onda na Mecânica Quântica? (DIFÍCIL)", "a",
         "a) Erwin Schrödinger\nb) Niels Bohr\nc) Werner Heisenberg\nd) Albert Einstein"),
    ]

    
    for n_pergunta, (pergunta, correta, opcoes) in enumerate(perguntas_gerais, 1):
        print(f"\n{n_pergunta}. {pergunta}")
        print(opcoes)

        while True:
            resposta = input("Resposta: ").lower()
            if resposta in ["a","b","c","d"]:
                break
            else:
                print("Resposta inválida!")

        if resposta == correta:
            print("Acertou! +1 ponto")
            pontos += 1
        else:
            print("Errou!")

        print("Pontuação:", pontos)
        time.sleep(0.5)

    if n_pergunta == 5:
            print("\nPrepare-se!!!! As perguntas vão ficar um pouco mais difíceis!\n")
            time.sleep(2)

    if n_pergunta == 10:
            print("\nPrepare-se!!!! As perguntas vão ficar MUITO MAIS DIFÍCEIS!!!!\n")
            time.sleep(2)



print("\n STATUS FINAL DO QUIZ DE CONHECIMENTOS GERAIS\n")
print("Pontuação final:", pontos, "/ 15")

if pontos <= 5:
        print(r""" Bem, parece que você não se saiu muito bem no quiz de Conhecimentos Gerais, mas não desanime, temos mais outros quizzes. Sua pontuação final foi de""", pontos, r"""pontos em 15 perguntas. Mas não se preocupe, o importante é participar e aprender!""")

elif pontos <= 10:
        print(r""" Você se saiu um pouco melhor no quiz de Conhecimentos Gerais, mas ainda tem muito a aprender. Sua pontuação final foi de""", pontos, r"""pontos em 15 perguntas. Continue praticando e tentando melhorar!""")

elif pontos <= 14:
        print(r""" Uau! Você se saiu muito bem no quiz de Conhecimentos Gerais, mostrando um bom conhecimento sobre o assunto. Sua pontuação final foi de""", pontos, r"""pontos em 15 perguntas. Continue assim e você será um verdadeiro especialista em conhcimentos gerais!""")

else:
        print(r"""PERFEITO!!!! Voce gabaritou o quiz de conhcimentos gerais e mostrou um conhecimento INCRÍVEL sobre o tema. VOCE É UM GRANDE GENIO!!!""")

    
print(r"""Como recompensa por ter completado o quiz, aqui está o selo de aprovação por ter completado este quiz de conhcimentos gerais: 🌎!""")
  
                                                                              






#  MATEMÁTICA 
if FASE == 2:
    os.system('cls||clear')
    print(r"""
           _   _____  __          _   __________  ___   _   
  /\/\    /_\ /__   \/__\/\/\    /_\ /__   \_   \/ __\ /_\  
 /    \  //_\\  / /\/_\ /    \  //_\\  / /\// /\/ /   //_\\ 
/ /\/\ \/  _  \/ / //__/ /\/\ \/  _  \/ //\/ /_/ /___/  _  \
\/    \/\_/ \_/\/  \__/\/    \/\_/ \_/\/ \____/\____/\_/ \_/
""")
    print('')


    print("Prepare-se! O quiz de Esportes vai começar em...") 
    for x in ["3","2","1"]:
        print(x)
        time.sleep(1)

    # PERGUNTAS MATEMÁTICA
    perguntas_matematica = [
        # FÁCIL
        ("1. Quanto é 2 + 2? (FÁCIL)", "a",
         "a) 4\nb) 5\nc) 3\nd) 6"), 

        ("2. Qual é a fórmula para calcular a área de um triângulo? (FÁCIL)", "b",
         "a) A = Base x Altura\nb) A = (Base x Altura) / 2\nc) A = Base + Altura\nd) A = (Base + Altura) / 2"),

        ("3. Qual é o valor de pi? (FÁCIL)", "c",
         "a) 3.16\nb) 3.15\nc) 3.14\nd) 3.17"),

        ("4. Qual é a fórmula para calcular a hipotenusa de um triângulo retângulo? (FÁCIL)", "d",
         "a) H = Cateto1 + Cateto2\nb) H = (Cateto1 x Cateto2) / 2\nc) H = Cateto1 x Cateto2\nd) H = √(Cateto1² + Cateto2²)"),

        ("5. Qual é o resultado de 5! (fatorial de 5)? (FÁCIL)", "c",
         "a) 180\nb) 25\nc) 120\nd) 60"),

        # MÉDIO
        ("6. Qual é a fórmula para calcular a média aritmética de um conjunto de números? (MÉDIO)", "a",
         "a) Média = Soma dos Números / Quantidade de Números\nb) Média = Soma dos Números x Quantidade de Números\nc) Média = Soma dos Números - Quantidade de Números\nd) Média = Soma dos Números + Quantidade de Números"),

        ("7. Quaal é o resultado de 12 x 12? (MÉDIO)", "d",
         "a) 180\nb) 160\nc) 244\nd) 144"),

        ("8. Qual é a fórmula para calcular a área de um círculo? (MÉDIO)", "b",
         "a) A = π x Raio\nb) A = π x Raio²\nc)A = 2 + π x Raio\nd) A = 2 x π x Raio²"),

        ("9. Qual é o resultado de 2 elevado à potência de 5? (MÉDIO)", "d",
         "a) 10\nb) 16\nc) 25\nd) 32"),

        ("10. O valor do seno de 60 é: (MÉDIO)", "a",
         "a) √3/2\nb) 1/2\nc) 0\nd) 1"),

        # DIFÍCIL
        ("11. Qual é a fórmula para calcular a área de um trapézio? (DIFÍCIL)", "c",
         "a) A = Base Maior x Base Menor\nb)A = (Base Maior + Base Menor) x Altura\nc) A = (Base Maior + Base Menor) x Altura) / 2\nd) A = (Base Maior x Altura) / 2"),

        ("12. Qual é o resultado de 7 elevado à potência de 3? (DIFÍCIL)", "a",
         "a) 343\nb) 512\nc) 729\nd) 216"),    

        ("13. Qual é a fórmula para calcular o volume de um cilindro? (DIFÍCIL)", "b",
         "a) V = π x Raio x Altura\nb) V = π x Raio² x Altura\nc) V = 2 x π x Raio x Altura\nd) V = 2 x π x Raio² x Altura"),

        ("14. Qual é o resultado de 5 elevado à potência de 5? (DIFÍCIL)", "c",
         "a) 125\nb) 625\nc) 3125\nd) 15625"),

        ("15. Qual é a fórmula para calcular a área de um losango? (DIFÍCIL)", "d",
         "a) A = Diagonal Maior x Diagonal Menor\nb) A = (Diagonal Maior + Diagonal Menor) / 2\nc) A = Diagonal Maior x Diagonal Menor / 2\nd) A = Diagonal Maior x Diagonal Menor / 2")
        
    ]

    for n_pergunta, (pergunta, correta, opcoes) in enumerate(perguntas_matematica, 1):
        print(f"\n{n_pergunta}. {pergunta}")
        print(opcoes)

        while True:
            resposta = input("Resposta: ").lower()
            if resposta in ["a","b","c","d"]:
                break
            else:
                print("Resposta inválida!")

        if resposta == correta:
            print("Acertou! +1 ponto")
            pontos += 1
        else:
            print("Errou!")

        print("Pontuação:", pontos)
        time.sleep(0.5)

    if n_pergunta == 5:
            print("\nPrepare-se!!!! As perguntas vão ficar um pouco mais difíceis!\n")
            time.sleep(2)

    if n_pergunta == 10:
            print("\nPrepare-se!!!! As perguntas vão ficar MUITO MAIS DIFÍCEIS!!!!\n")
            time.sleep(2)


            print("\n STATUS FINAL DO QUIZ DE MATEMÁTICA\n")
            print("Pontuação final:", pontos, "/ 15")          

    if pontos <= 5:
        print(r""" Bem, parece que você não se saiu muito bem no quiz de Matemática, mas não desanime, temos mais outros quizzes. Sua pontuação final foi de""", pontos, r"""pontos em 15 perguntas. Mas não se preocupe, o importante é participar e aprender!""") 

    elif pontos <= 10:
        print(r""" Você se saiu um pouco melhor no quiz de Matemática, mas ainda tem muito a aprender. Sua pontuação final foi de""", pontos, r"""pontos em 15 perguntas. Continue praticando e tentando melhorar!""")  

    elif pontos <= 14:
        print(r""" Uau! Você se saiu muito bem no quiz de Matemática, mostrando um bom conhecimento sobre o assunto. Sua pontuação final foi de""", pontos, r"""pontos em 15 perguntas. Continue assim e você será um verdadeiro especialista em matemática!""")

    else:
        print(r"""PERFEITO!!!! Voce gabaritou o quiz de matemática e mostrou um conhecimento INCRÍVEL sobre o tema. VOCE É UM GRANDE GENIO!!!""")


    print(r"""Como recompensa por ter completado o quiz, aqui está o selo de aprovação por ter completado este quiz de matemática: 🧮!""")





#  ESPORTES
if FASE == 1:
    os.system('cls||clear')
    print(r"""
   __  __    ___  ___  __  _____  __  __    
  /__\/ _\  / _ \/___\/__\/__   \/__\/ _\   
 /_\  \ \  / /_)//  // \//  / /\/_\  \ \    
//__  _\ \/ ___/ \_// _  \ / / //__  _\ \   
\__/  \__/\/   \___/\/ \_/ \/  \__/  \__/   
""")
    print('')

    print("Prepare-se! O quiz de Esportes vai começar em...")
    for x in ["3","2","1"]:
        print(x)
        time.sleep(1)

    # PERGUNTAS EPORTES
    perguntas_esportes = [
        # FÁCIL
        ("1. Quantas copas do mundo tem o Brasil? (FÁCIL)", "d",
         "a) 2\nb) 3\nc) 4\nd) 5"),

        ("2. Qual o maior vencedor piloto de Fórmula 1 do Brasil? (FÁCIL)", "a",
         "a) Ayrton Senna\nb) Nelson Piquet\nc) Rubens Barrichello\nd) Felipe Massa"),

        ("3. Quais são os principais objetos utilizados em uma partida de Tênis de Mesa? (FÁCIL)", "b",
         "a) Mesa, tacos, bola e rede\nb) Mesa, rede, raquetes e bola\nc) Cesta, dardo, rede e mesa\nd) Chuteiras, bola, rede e mesa"),

        ("4. Que esporte Usain Bolt pratica? (FÁCIL)", "c",
         "a) Tênis de mesa\nb) Futebol\nc) Atletismo\nd) Basquete"),

        ("5.Qual é o esporte em que os atletas usam luvas no ringue? (FÁCIL)", "a",
         "a) Boxe\nb) Jiu-Jitsu\nc) Karatê\nd) Muay Thai"),
        
        # MÉDIO
        ("6. Em que país aconteceram as Olimpíadas de 2016? (MÉDIO)", "b",
         "a) Japão\nb) Brasil\nc) Rússia\nd) China"),

        ("7. Qual é o esporte em que Serena Williams e Federer competem? (MÉDIO)", "c",
         "a) Basquete\nb) Atletismo\nc) Tênis\nd) Vôlei"),

        ("8. A competição Tour de France é de que esporte? (MÉDIO)", "d",
         "a) Skate\nb) Tênis\nc) Natação\nd) Ciclismo"),

        ("9. Qual é o time em que Michael Jordan se tornou ídolo? (MÉDIO)", "b",
         "a) Los Angeles Lakers\nb) Chicago Bulls\nc) Miami Heat\nd) Golden State Warriors"),

        ("10. Em qual modalidade olímpica a atlleta Simone Biles compete? (MÉDIO)", "a",
         "a) Ginástica Artística\nb) Nado Artístico\nc) Ginástica Rítmica\nd) Ginástica de Trampolim"),

        # DIFÍCIL
        ("11. Em qual estádio o clube inglês Newcastle United manda seus jogos? (DIFÍCIL)", "c",
         "a) Old Trafford\nb) Anfield\nc) St James' Park\nd) Stamford Bridge"),

        ("12. Em que ano a NBA Finals teve pela primeira vez uma série decidida em um 7 após uma virada de 3-1? (DIFÍCIL)", "a",
         "a) 2016\nb) 2015\nc) 2017\nd) 2018"),

        ("13.  Em que ano e lugar foram realizados os primeiros jogos olímpicos da história? (DIFÍCIL)", "c",
         "a) 776 a.C, Atenas, Grécia\nb) 774 a.C, Roma, Itália\nc) 776 a.C, Olímpia, Grécia\nd) 774 a.C, Alexandria, Egito"),

        ("14. Qual clube brasileiro é o maior vencedor de um campeonato estadual? (DIFÍCIL)", "d",
         "a) Sport Club do Recife\nb) Paysandu\nc) Internacional\nd) ABC Futebol Clube"),

        ("15. Quem foi o campeão e artilheiro da Copa do Mundo de 1982? (DIFÍCIL)", "a",
         "a) Itália, Paolo Rossi\nb) Argentina, Diego Maradona\nc) Inglaterra, Jimmy Greaves\nd) Alemanha, Gerd Müller"),
    ]

    
    for n_pergunta, (pergunta, correta, opcoes) in enumerate(perguntas_esportes, 1):
        print(f"\n{n_pergunta}. {pergunta}")
        print(opcoes)

        while True:
            resposta = input("Resposta: ").lower()
            if resposta in ["a","b","c","d"]:
                break
            else:
                print("Resposta inválida!")

        if resposta == correta:
            print("Acertou! +1 ponto")
            pontos += 1
        else:
            print("Errou!")

        print("Pontuação:", pontos)
        time.sleep(0.5)

    if n_pergunta == 5:
            print("\nPrepare-se!!!! As perguntas vão ficar um pouco mais difíceis!\n")
            time.sleep(2)

    if n_pergunta == 10:
            print("\nPrepare-se!!!! As perguntas vão ficar MUITO MAIS DIFÍCEIS!!!!\n")
            time.sleep(2)




            print("\n STATUS FINAL DO QUIZ DE ESPORTES\n")
            print("Pontuação final:", pontos, "/ 15")

    if pontos <= 5:
        print(r""" Bem, parece que você não se saiu muito bem no quiz de Esportes, mas não desanime, temos mais outros quizzes. Sua pontuação final foi de""", pontos, r"""pontos em 15 perguntas. Mas não se preocupe, o importante é participar e aprender!""")

    elif pontos <= 10:
        print(r""" Você se saiu um pouco melhor no quiz de Esportes, mas ainda tem muito a aprender. Sua pontuação final foi de""", pontos, r"""pontos em 15 perguntas. Continue praticando e tentando melhorar!""")

    elif pontos <= 14:
        print(r""" Uau! Você se saiu muito bem no quiz de Esportes, mostrando um bom conhecimento sobre o assunto. Sua pontuação final foi de""", pontos, r"""pontos em 15 perguntas. Continue assim e você será um verdadeiro especialista em esportes!""")

    else:
        print(r"""PERFEITO!!!! Voce gabaritou o quiz de esportes e mostrou um conhecimento INCRÍVEL sobre o tema. VOCE É UM GRANDE GENIO!!!""")

    
    print(r"""Como recompensa por ter completado o quiz, aqui está o selo de aprovação por ter completado este quiz de esportes: 🏅!""")
