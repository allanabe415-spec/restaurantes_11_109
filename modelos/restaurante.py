from modelos.cardapio.item_cardapio import ItemCardapio
from modelos.avaliacao import Avaliacao

class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self.nome = nome.title()
        self.categoria = categoria.upper()
        self.ativo = False
        self.cardapio = []
        self.avaliacao = []
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f'{self.nome} ; {self.categoria}'
    
    def alternar_estado(self):
        self.ativo = not self.ativo

    @classmethod
    def listar_restaurantes(cls):
        print(f'{'Nome do restaurante:'.ljust(25)} | {'Categoria'.ljust(25)} | {'Avaliações:'.ljust(25)} | {'Status:'.ljust(25)} ')
        for i in cls.restaurantes:
            status = "Ativo" if i.ativo else "Desativado"
            print(f'{i.nome.ljust(25)} | {i.categoria.ljust(25)} | {str(i.media_avaliacao).ljust(25)} | {status.ljust(25)}')

    def receber_nota(self, cliente, nota):
        if 0< nota <= 5:
            avaliacao = Avaliacao(cliente, nota)
            self.avaliacao.append(avaliacao)
       
       
    @property
    def media_avaliacao(self):

        if not self.avaliacao:
            return '-'

        soma_das_notas = 0
        for i in self.avaliacao:
            soma_das_notas += i.nota
            quantidade_de_notas = len(self.avaliacao)
            media = round(soma_das_notas / quantidade_de_notas, 1)
            return media
        
    def adicionar_no_cardapio(self, item):
        if isinstance(item, ItemCardapio):
         self.cardapio.append(item)

    def mostrar_cardapio(self):
     print(f'Cardápio do restaurante {self.nome}')
     print(f'{'Item:'.ljust(25)} | {'Preço:'.ljust(10)}')

     for item in self.cardapio:
        print(f'{item.nome.ljust(25)} | R$ {str(item.preco).ljust(10)}')
        
    """-- FIM DA CLASSE --"""
