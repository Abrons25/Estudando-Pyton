class Restaurante:
    restaurantes = []


    def __init__ (self,nome,categoria):   
        self.nome = nome
        self.categoria = categoria  
        self._ativo = False
        Restaurante.restaurantes.append(self)
    
    def __str__(self):
        return f'{self.nome} | {self.categoria}'
    
    def lista_restaurantes():
        for restaurante in Restaurante.restaurantes:
            print(f'{restaurante.nome} | {restaurante.categoria}')

    @property
    def ativo(self):
       return "verdadeiro" if self._ativo else "falso"
    
    
restaurante_praca = Restaurante('praca','goumet')
restaurante_pizza = Restaurante('pizza', 'italiana')


Restaurante.lista_restaurantes()
