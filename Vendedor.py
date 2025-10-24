from Empregado import Empregado

class Vendedor(Empregado):
    def __init__(self, nome="", endereco="", telefone="", codigo_setor=0, salario_base=0.0, imposto=0.0, valor_vendas=0.0, comissao=0.0):
        """Construtor da classe Vendedor"""
        super().__init__(nome, endereco, telefone, codigo_setor, salario_base, imposto)
        self._valor_vendas = valor_vendas
        self._comissao = comissao
    
    # Getters
    def get_valor_vendas(self):
        return self._valor_vendas
    
    def get_comissao(self):
        return self._comissao
    
    # Setters
    def set_valor_vendas(self, valor_vendas):
        self._valor_vendas = valor_vendas
    
    def set_comissao(self, comissao):
        self._comissao = comissao
    
    def calcular_salario(self):
        """Calcula o salário do vendedor (salário base - imposto + comissão)"""
        salario_empregado = super().calcular_salario()
        comissao_valor = self._valor_vendas * (self._comissao / 100)
        return salario_empregado + comissao_valor
    
    def __str__(self):
        return (f"Vendedor({super().__str__()}, Valor Vendas: R$ {self._valor_vendas:.2f}, "
                f"Comissão: {self._comissao}%, Salário Total: R$ {self.calcular_salario():.2f})")