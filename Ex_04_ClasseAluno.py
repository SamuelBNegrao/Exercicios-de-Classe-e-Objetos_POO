class Aluno:
    def __init__(self, nome, notas):
        self.nome = nome
        self.notas = notas

    def adicionar_notas(self, lista_notas):
        self.notas.extend(lista_notas)

    def media(self):
            return sum(self.notas) / len(self.notas)
    
    def situacao(self):
        media = self.media()
        if media >= 7:
            return f'Aluno {self.nome} aprovado com média {media:.1f}'
        else:
            return f'Aluno {self.nome} reprovado com média {media:.1f}'
        
# Criando objetos (instâncias)
aluno1 = Aluno('Maria', [])
# Chamando os métodos
aluno1.adicionar_notas([8.0, 6.5, 7.5])
print(aluno1.situacao())