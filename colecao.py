import os
jogos = []
filmes = []
musicas = []
def criar_filme(nome, nota):
    return {"nome": nome, "nota": nota}
def criar_jogo(nome, status):
   return {"nome": nome, "status": status}
def criar_musica(nome, nota):
    return {"nome": nome, "nota": nota}

def resumo_colecao(j, f, m):
 contagemfilmes = len(f)
 contagemjogos= len(j)
 contagemmusicas = len(m)
 resumo = f"Você já logou {contagemfilmes} filmes, {contagemjogos} jogos e {contagemmusicas} músicas."
 return resumo
 
while True:


    print("Bem vindo a sua coleção!\n")
    respostageral = input("Selecione o que deseja acessar:\n 1- Filmes \n 2- Jogos\n 3- Músicas\n 4- Resumo geral\n Eu quero: ")
    if respostageral == "1":
     while True:
      os.system('cls')
      respostafilme = input("Selecione o que deseja fazer:\n 1- Adicionar um filme \n 2- Listar meus filmes \n 3- Voltar para o menu inicial\n Eu quero: ")
      if respostafilme == "1":
        os.system('cls')
        nomefilme=input("Qual é o nome do seu fime? ")
        notafilme = input ("que nota você dá para esse filme? (0-10) ")
        pass
        os.system('cls')
        novo_filme = criar_filme(nomefilme, notafilme)
        filmes.append(novo_filme)

     
      elif respostafilme == "2":
       os.system('cls')
       for x in filmes:
          print(f"Filme: {x['nome']} | Nota: {x['nota']}")
    
       input("\nDeseja voltar pro menu de filmes? Pressione ENTER para confirmar.")
       os.system('cls')
      elif respostafilme == "3":
       os.system('cls')

       break
      else:
         os.system('cls')
         print("Digite apenas 1, 2 ou 3.\n")
         input("Pressione ENTER para tentar de novo.")
         os.system('cls')

    elif respostageral == "2":
       while True:
             os.system('cls')
             respostajogo = input("Selecione o que deseja fazer:\n 1- Adicionar um jogo \n 2- Listar meus jogos \n 3- Voltar para o menu inicial\n Eu quero: ")
             if respostajogo == "1":
               os.system('cls')
               nomejogo=input("Qual é o nome do seu jogo? ")
               statusjogo = input ("qual o status desse jogo? ")
               pass
               os.system('cls')
       
               novo_jogo = criar_jogo(nomejogo, statusjogo)
               jogos.append(novo_jogo)

             elif respostajogo == "2":
              os.system('cls')
              for x in jogos:
                  print(f"Jogo: {x['nome']} | Status: {x['status']}")
              input("\nDeseja voltar pro menu de jogos? Pressione ENTER para confirmar.")
              os.system('cls')
             elif respostajogo == "3":
              os.system('cls')
       
              break
             else:
               os.system('cls')
               print("Digite apenas 1, 2 ou 3.\n")
               input("Pressione ENTER para tentar de novo.")
               os.system('cls')
    elif respostageral == "3":
                  while True:
                   os.system('cls')
                   respostamusica = input("Selecione o que deseja fazer:\n 1- Adicionar uma música \n 2- Listar minhas músicas \n 3- Voltar para o menu inicial\n Eu quero: ")
                   if respostamusica == "1":
                     os.system('cls')
                     nomemusica=input("Qual é o nome da música? ")
                     notamusica = input ("que nota você dá para essa música? (0-10) ")
                     pass
                     os.system('cls')
             
                     novamusica = criar_musica(nomemusica, notamusica)
                     musicas.append(novamusica)
                     
                   elif respostamusica == "2":
                    os.system('cls')
                    for x in musicas:
                        print(f"Música: {x['nome']} | Nota: {x['nota']}")
                    input("\nDeseja voltar pro menu de músicas? Pressione ENTER para confirmar.")
                    os.system('cls')
                   elif respostamusica == "3":
                      break
                   else:
                      os.system('cls')
                      print("Digite apenas 1, 2 ou 3.\n")
                      input("Pressione ENTER para tentar de novo.")
                      os.system('cls') 

    elif respostageral == "4":
       os.system('cls')
       resumao = resumo_colecao(jogos, filmes, musicas)
       print (resumao)
       
    else: 
       os.system('cls')
       print("Digite apenas 1, 2 ou 3.\n")
       input("Pressione ENTER para tentar de novo.")
       os.system('cls')
     


                 
    
