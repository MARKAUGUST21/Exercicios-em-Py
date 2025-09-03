class Departamentos:
    salario = 0 
    soma = salario + salario
    
    
    def __init__(self, nomeDoDepartamento, codigo):
        self.nome = nomeDoDepartamento
        self.codigo = codigo
    @property
    def nome(self):
        return self.__nome
    @nome.setter
    def nome(self, nomeDoDepartamento):
        self.__nome = nomeDoDepartamento
    @property
    def codigo(self):
        return self.__codigo
    @codigo.setter
    def codigo(self, codigo):
        self.__codigo = codigo
for i in range(3):
    nome = input('Digite o nome do departamento: ')
    codigo = int(input('Digite o código do departamento: '))
    departamento = Departamentos(nome, codigo)
    break
print(f'Departamento: {departamento.nome} - Código: {departamento.codigo}')
 