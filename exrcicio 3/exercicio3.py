class Livro:
    def __init__ (self, titulo, autor, ano_publicacao):
        self.autor = autor
        self.titulo = titulo
        self.ano_publicacao = ano_publicacao
        self.disponivel = True

    def __str__(self):
        return(f"O livro {self.titulo} foi escrito por {self.autor} em {self.ano_publicacao}") 
    
    def emprestar (self):
        self.disponivel = False

    def verificar_disponibilidade(ano):
        livros_disponiveis = [livro for livro in Livro.livros if livro.ano_publicacao == ano and livro.disponivel]
        return livros_disponiveis


        

livro1 = Livro ('Memórias Póstumas de Brás Cubas', 'Machado de Assis', 1881 )
livro2 = Livro ('O Cortiço', 'Aluísio Azevedo', 1890)

print(livro1)
print(livro2)

livro3 = Livro("Python Cookbook", "Samuel Developer", 2019)
print(f"Antes de emprestar: Livro disponível? {livro3.disponivel}")
livro3.emprestar()
print(f"Depois de emprestar: Livro disponível? {livro3.disponivel}")

Livro.livros = [livro1, livro2, livro3]