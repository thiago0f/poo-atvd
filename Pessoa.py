class Pessoa:
    def __init__(self, nome="", endereco="", telefone=""):
        """Construtor padrão e com parâmetros opcionais"""
        self._nome = nome
        self._endereco = endereco
        self._telefone = telefone
    
    # Getters
    def get_nome(self):
        return self._nome
    
    def get_endereco(self):
        return self._endereco
    
    def get_telefone(self):
        return self._telefone
    
    # Setters
    def set_nome(self, nome):
        self._nome = nome
    
    def set_endereco(self, endereco):
        self._endereco = endereco
    
    def set_telefone(self, telefone):
        self._telefone = telefone
    
    def __str__(self):
        return f"Pessoa(Nome: {self._nome}, Endereço: {self._endereco}, Telefone: {self._telefone})"