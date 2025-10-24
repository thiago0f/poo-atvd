from Pessoa import Pessoa

class Empregado(Pessoa):
    def __init__(self, nome="", endereco="", telefone="", codigo_setor=0, salario_base=0.0, imposto=0.0):
        """Construtor da classe Empregado"""
        super().__init__(nome, endereco, telefone)
        self._codigo_setor = codigo_setor
        self._salario_base = salario_base
        self._imposto = imposto
    
    # Getters
    def get_codigo_setor(self):
        return self._codigo_setor
    
    def get_salario_base(self):
        return self._salario_base
    
    def get_imposto(self):
        return self._imposto
    
    # Setters
    def set_codigo_setor(self, codigo_setor):
        self._codigo_setor = codigo_setor
    
    def set_salario_base(self, salario_base):
        self._salario_base = salario_base
    
    def set_imposto(self, imposto):
        self._imposto = imposto
    
    # Método para calcular salário
    def calcular_salario(self):
        """Calcula o salário líquido após desconto de impostos"""
        return self._salario_base - (self._salario_base * (self._imposto / 100))
    
    def __str__(self):
        return (f"Empregado({super().__str__()}, Código Setor: {self._codigo_setor}, "
                f"Salário Base: R$ {self._salario_base:.2f}, Imposto: {self._imposto}%, "
                f"Salário Líquido: R$ {self.calcular_salario():.2f})")