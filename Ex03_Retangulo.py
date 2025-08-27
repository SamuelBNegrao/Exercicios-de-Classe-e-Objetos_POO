class Retangulo: 
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    def area(self):
        print(f'A área do Retângulo é de {self.largura * self.altura}')
    
    def perimetro(self):
        print(f'O perímetro do Retângulo é de {2 * (self.largura + self.altura)}')
    
# Criando objetos (instâncias)
retangulo1 = Retangulo(5,3)
retangulo1.area()
retangulo1.perimetro()