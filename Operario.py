from Empregado import Empregado

class Operario(Empregado):
    def __init__(self, nome="", endereco="", telefone="", codigo_setor=0, salario_base=0.0, imposto=0.0, valor_producao=0.0, comissao=0.0):
        """Construtor da classe Operario"""
        super().__init__(nome, endereco, telefone, codigo_setor, salario_base, imposto)
        self._valor_producao = valor_producao
        self._comissao = comissao
    
    # Getters
    def get_valor_producao(self):
        return self._valor_producao
    
    def get_comissao(self):
        return self._comissao
    
    # Setters
    def set_valor_producao(self, valor_producao):
        self._valor_producao = valor_producao
    
    def set_comissao(self, comissao):
        self._comissao = comissao
    
    def calcular_salario(self):
        """Calcula o salário do operário (salário base - imposto + comissão)"""
        salario_empregado = super().calcular_salario()
        comissao_valor = self._valor_producao * (self._comissao / 100)
        return salario_empregado + comissao_valor
    
    def __str__(self):
        return (f"Operario({super().__str__()}, Valor Produção: R$ {self._valor_producao:.2f}, "
                f"Comissão: {self._comissao}%, Salário Total: R$ {self.calcular_salario():.2f})")