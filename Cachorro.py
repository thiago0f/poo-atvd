from Animal import Animal

class Cachorro(Animal):
    def __init__(self, nome, idade):
        """Construtor da classe Cachorro"""
        super().__init__(nome, idade)
    
    def emitir_som(self):
        """Implementação do método abstrato para emitir som"""
        print(f"O cachorro {self._nome} está latindo: Au Au!")
    
