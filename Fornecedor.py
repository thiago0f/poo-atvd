from Pessoa import Pessoa

class Fornecedor(Pessoa):
    def __init__(self, nome="", endereco="", telefone="", valor_credito=0.0, valor_divida=0.0):
        """Construtor da classe Fornecedor"""
        super().__init__(nome, endereco, telefone)
        self.__valor_credito = valor_credito
        self.__valor_divida = valor_divida
    
    # Getters
    def get_valor_credito(self):
        return self.__valor_credito
    
    def get_valor_divida(self):
        return self.__valor_divida
    
    # Setters
    def set_valor_credito(self, valor_credito):
        self.__valor_credito = valor_credito
    
    def set_valor_divida(self, valor_divida):
        self.__valor_divida = valor_divida
    
    # Método específico
    def obter_saldo(self):
        """Calcula a diferença entre crédito e dívida"""
        return self.__valor_credito - self.__valor_divida
    
    def __str__(self):
        return f"Fornecedor({super().__str__()}, Crédito: {self.__valor_credito}, Dívida: {self.__valor_divida}, Saldo: {self.obter_saldo()})"