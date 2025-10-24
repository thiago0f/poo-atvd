from Animal import Animal

class Veterinario:
    def __init__(self):
        """Construtor da classe Veterinario"""
        pass
    
    def examinar(self, animal: Animal):
        """Examina um animal e o faz emitir um som"""
        print(f"\n--- O veterinário está examinando {animal.get_nome()} ---")
        animal.emitir_som()