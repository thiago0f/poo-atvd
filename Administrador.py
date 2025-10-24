from Empregado import Empregado

class Administrador(Empregado):
    def __init__(self, nome="", endereco="", telefone="", codigo_setor=0, salario_base=0.0, imposto=0.0, ajuda_de_custo=0.0):
        """Construtor da classe Administrador"""
        super().__init__(nome, endereco, telefone, codigo_setor, salario_base, imposto)
        self._ajuda_de_custo = ajuda_de_custo
    
    # Getter e Setter
    def get_ajuda_de_custo(self):
        return self._ajuda_de_custo
    
    def set_ajuda_de_custo(self, ajuda_de_custo):
        self._ajuda_de_custo = ajuda_de_custo
    
    def calcular_salario(self):
        """Calcula o salário do administrador (salário base - imposto + ajuda de custo)"""
        salario_empregado = super().calcular_salario()
        return salario_empregado + self._ajuda_de_custo
    
    def __str__(self):
        return (f"Administrador({super().__str__()}, Ajuda de Custo: R$ {self._ajuda_de_custo:.2f}, "
                f"Salário Total: R$ {self.calcular_salario():.2f})")