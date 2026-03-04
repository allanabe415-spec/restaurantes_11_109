from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

sushi = Restaurante('Japa food', 'Japonesa')
sushi.receber_nota('Maria', 4)
sushi.receber_nota('Marcos', 3)
sushi.receber_nota('Alice', 4)

suco_de_uva = Bebida('Suco de uva', 5, '200ml')
sushi.adicionar_no_cardapio(suco_de_uva)

prato = Prato('Arroz Carreteiro', 10, 'Arroz com carne seca')
sushi.adicionar_no_cardapio(prato)

marmita = Restaurante('Marmita da tia', 'Comida caseira')
marmita.receber_nota('Lara', 3)
marmita.receber_nota('maiara', 5)
marmita.receber_nota('lucas', 5)

#sushi.mostrar_cardapio()
'''- FIM -'''



def exibir_menu():
    print('AROMA DA CASA'.center(40))
    print('=' * 40)
    print('1_ Cadastrar restaurante')
    print('2_ Listar restaurantes')
    print('3_ Alternar estado do restaurante')
    print('4_ Adicionar Avaliação')
    print('5_ Adicionar item ao cardápio')
    print('6_ Exibir cardápio')
    print('7_ Sair')

def sair():
  print('Encerrando o programa!')
    

def escolher_opcao():
    while True:
        exibir_menu()
        opcao = input('Escolha a opção dsejada: ')

        if opcao == '1':
         nome = input('Nome do restaurante que você quer cadastrar: ')
         categoria = input('Categoria: ')
         Restaurante(nome, categoria)
         print('Restaurante cadastrado com sucesso!')

        elif opcao == '2':
            Restaurante.listar_restaurantes()

        elif opcao == '3':
         nome_restaurante = input('Digite o nome do restaurante: ')
    
         for restaurante in Restaurante.restaurantes:
          if restaurante.nome.lower() == nome_restaurante.lower():
            restaurante.alternar_estado()
            print('Status alterado com sucesso!')
            break
         else:
          print('Restaurante não encontrado.')

        elif opcao == '4':
           nome_restaurante = input('Qual o restaurante que você quer avaliar: ')
           nota = float(input('Dê a sua avaliação: '))

           for restaurante in Restaurante.restaurantes:
             if restaurante.nome.lower() == nome_restaurante.lower():
               restaurante.receber_nota('cliente', nota)
               print('Avaliação feita com sucesso!')
               break
             else:
              print('Restaurante não encontrado.')

        elif opcao == '5':
          nome_restaurante = input('Digite o nome do restaurante: ')
    
          for restaurante in Restaurante.restaurantes:
              if restaurante.nome.lower() == nome_restaurante.lower():
               nome_item = input('Nome do item: ')
               preco = float(input('Preço: '))
            
               novo_item = Prato(nome_item, preco, 'Descrição')
               restaurante.adicionar_no_cardapio(novo_item)
               print('Item adicionado com sucesso!')
               break
          else:
           print('Restaurante não encontrado.')
          
        elif opcao == '6':
          nome_restaurante = input('Digite o nome do restaurante: ')
    
          for restaurante in Restaurante.restaurantes:
            if restaurante.nome.lower() == nome_restaurante.lower():
               restaurante.mostrar_cardapio()
               break
          else:
           print('Restaurante não encontrado.')

        elif opcao =='7':
          sair()
          break
          

escolher_opcao()        