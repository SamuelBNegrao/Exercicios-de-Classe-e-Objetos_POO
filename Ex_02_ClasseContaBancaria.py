class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print(f'Depositado, {self.titular}! Novo saldo: {self.saldo}')

    def sacar(self,valor):
        self.saldo -= valor
        print(f'Saque realizado, {self.titular}! Novo saldo: {self.saldo}')
        
    def exibir_saldo(self):
        print(f'Saldo atual: {self.saldo}')

# Criando objetos (instâncias)
conta1 = ContaBancaria('João', 1000)
# Chamando os métodos
conta1.depositar(500)
conta1.sacar(300)
conta1.exibir_saldo()