from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome, idade):
        """Construtor da classe Animal"""
        self._nome = nome
        self._idade = idade
    
    # Getters
    def get_nome(self):
        return self._nome
    
    def get_idade(self):
        return self._idade
    
    # Setters
    def set_nome(self, nome):
        self._nome = nome
    
    def set_idade(self, idade):
        self._idade = idade
    
    @abstractmethod
    def emitir_som(self):
        """Método abstrato para emitir som"""
        pass
    
    def correr(self):
        """Método comum para correr"""
        print(f"{self._nome} está correndo.")