class Pessoa:
    def __init__(self, nome='', idade = 0, profissão=''):
        self.nome = nome
        self.idade = idade
        self.profissão = profissão

    def __str__(self):
        return f" meu nome é {self.nome} tenho {self.idade} anos e sou {self.profissão}"
    
    @property 
    def saudacao(self):
        if self.profissão:
            return f"meu nome é {self.nome} tenho {self.idade} anos e sou {self.profissão}"
        else:
            return f"meu nome é {self.nome} tenho {self.idade} anos"
        
    def aniversario(self):
        self.idade += 1

# Criando 3 instâncias da classe Pessoa
pessoa1 = Pessoa('Alice', 25, 'Engenheira')
pessoa2 = Pessoa('Luiza', 30, 'Desenvolvedor')
pessoa3 = Pessoa('Jaque', 22)

# Utilizando o método de instância aniversario para aumentar a idade de uma pessoa
pessoa1.aniversario()
pessoa3.aniversario()

# Imprimindo informações após aniversário
print("Informações após aniversário:")
print(pessoa1)
print(pessoa3)
print()

# Utilizando o método de classe saudacao para exibir mensagens personalizadas
print(pessoa1.saudacao)
print(pessoa2.saudacao)
print(pessoa3.saudacao)