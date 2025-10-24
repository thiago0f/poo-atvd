from Animal import Animal

class Preguica(Animal):
    def __init__(self, nome, idade):
        """Construtor da classe Preguica"""
        super().__init__(nome, idade)
    
    def emitir_som(self):
        """Implementação do método abstrato para emitir som"""
        print(f"A preguiça {self._nome} emite um som lento.")
    
    def correr(self):
        """Sobrescreve o método correr para a preguiça"""
        print(f"A preguiça {self._nome} não corre. Ela se move lentamente.")
    
    def subir_em_arvores(self):
        """Método específico da preguiça"""
        print(f"A preguiça {self._nome} está subindo em árvores.")