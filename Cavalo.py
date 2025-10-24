from Animal import Animal

class Cavalo(Animal):
    def __init__(self, nome, idade):
        """Construtor da classe Cavalo"""
        super().__init__(nome, idade)
    
    def emitir_som(self):
        """Implementação do método abstrato para emitir som"""
        print(f"O cavalo {self._nome} está relinchando: Iiiiihhh!")
    
