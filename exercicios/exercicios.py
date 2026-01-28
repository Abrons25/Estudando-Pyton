class Restaurante:
    def __init__(self, nome, categoria, endereco, capacidade):
        self.nome = nome.title()
        self.categoria = categoria.upper()
        self.endereco = endereco
        self.capacidade = capacidade
        self.ativo = False

    def __str__(self):
        status = "✅ Aberto" if self.ativo else "❌ Fechado"
        return f"{self.nome.ljust(20)} | {self.categoria.ljust(15)} | {status.ljust(10)} | Cap: {str(self.capacidade).ljust(3)} | End: {self.endereco}"
    
    def alternar_estado(self):
        """Muda o estado do restaurante de Ativo para Inativo e vice-versa"""
        self.ativo = not self.ativo


class Cliente:
    def __init__(self, nome, email, telefone, cidade):
        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.cidade = cidade
        self.pontos_fidelidade = 0

    def __str__(self):
        return f"{self.nome.ljust(20)} | {self.email.ljust(25)} | Pontos: {str(self.pontos_fidelidade).ljust(5)} | {self.cidade}"

    def adicionar_pontos(self, quantidade):
        """Adiciona pontos ao programa de fidelidade do cliente"""
        if quantidade > 0:
            self.pontos_fidelidade += quantidade

# --- INSTANCIANDO OBJETOS (EXEMPLOS) ---

# Criando Restaurantes
restaurante1 = Restaurante('Sabor do Brasil', 'Brasileira', 'Av. Paulista, 1000', 50)
restaurante2 = Restaurante('Sushi Zen', 'Japonesa', 'Rua Liberdade, 50', 30)
restaurante3 = Restaurante('La Pizza', 'Italiana', 'Rua das Flores, 200', 80)

# Ativando alguns restaurantes
restaurante1.alternar_estado()
restaurante3.alternar_estado()

# Criando Clientes
cliente1 = Cliente('Marcos Oliveira', 'marcos@email.com', '(11) 98888-7777', 'São Paulo')
cliente2 = Cliente('Julia Costa', 'julia.c@email.com', '(21) 97777-6666', 'Rio de Janeiro')
cliente3 = Cliente('Ricardo Silva', 'ricardo@email.com', '(31) 96666-5555', 'Belo Horizonte')

# Simulando ações de clientes (ganhando pontos)
cliente1.adicionar_pontos(150)
cliente2.adicionar_pontos(50)

# --- EXIBIÇÃO NO TERMINAL ---

print("-" * 90)
print("LISTAGEM DE RESTAURANTES")
print("-" * 90)
print(f"{'NOME'.ljust(20)} | {'CATEGORIA'.ljust(15)} | {'STATUS'.ljust(11)} | {'LOT'.ljust(8)} | ENDEREÇO")
print(restaurante1)
print(restaurante2)
print(restaurante3)

print("\n")

print("-" * 90)
print("LISTAGEM DE CLIENTES")
print("-" * 90)
print(f"{'NOME'.ljust(20)} | {'EMAIL'.ljust(25)} | {'FIDELIDADE'} | CIDADE")
print(cliente1)
print(cliente2)
print(cliente3)
print("-" * 90)