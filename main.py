from Pessoa import Pessoa
from Fornecedor import Fornecedor
from Empregado import Empregado
from Administrador import Administrador
from Operario import Operario
from Vendedor import Vendedor

from Animal import Animal
from Cachorro import Cachorro
from Cavalo import Cavalo
from Preguica import Preguica
from Veterinario import Veterinario

def main():
    print("============== TESTE HIERARQUIA PESSOA/EMPREGADO ==============")
    
    print("\n--- Teste Classe Pessoa ---")
    pessoa = Pessoa("Carlos Silva", "Rua das Flores, 123", "(11) 99999-9999")
    print(pessoa)
    
    print("\n--- Teste Classe Fornecedor ---")
    fornecedor = Fornecedor("Distribuidora Beta", "Rua Comercial, 456", "(21) 88888-8888", 50000.00, 15000.00)
    print(fornecedor)
    print(f"Saldo do fornecedor: R$ {fornecedor.obter_saldo():.2f}")
    
    print("\n--- Teste Classe Empregado ---")
    empregado = Empregado("Ana Beatriz", "Av. Central, 789", "(31) 77777-7777", 101, 3000.00, 15.0)
    print(empregado)
    print(f"Salário líquido do empregado: R$ {empregado.calcular_salario():.2f}")
    
    print("\n--- Teste Classe Administrador ---")
    administrador = Administrador("Maria Admin", "Rua Administrativa, 101", "(41) 66666-6666", 201, 4000.00, 20.0, 1500.00)
    print(administrador)
    print(f"Salário total do administrador: R$ {administrador.calcular_salario():.2f}")
    
    print("\n--- Teste Classe Operario ---")
    operario = Operario("Pedro Op", "Rua Operária, 202", "(51) 55555-5555", 301, 2500.00, 10.0, 12000.00, 5.0)
    print(operario)
    print(f"Salário total do operário: R$ {operario.calcular_salario():.2f}")
    
    print("\n--- Teste Classe Vendedor ---")
    vendedor = Vendedor("Carla Vend", "Rua das Vendas, 303", "(61) 44444-4444", 401, 3500.00, 12.0, 25000.00, 7.0)
    print(vendedor)
    print(f"Salário total do vendedor: R$ {vendedor.calcular_salario():.2f}")
    
    print("\n\n============== TESTE HIERARQUIA ANIMAL/POLIMORFISMO ==============")
    
    print("\n--- Criação e Teste Polimórfico de Animais ---")
    cachorro = Cachorro("Rex", 5)
    cavalo = Cavalo("Pé-de-Pano", 10)
    preguica = Preguica("Soneca", 8)
    
    animais = [cachorro, cavalo, preguica]
    
    for animal in animais:
        print(f"\nAnimal: {animal.get_nome()}")
        animal.emitir_som()
        if isinstance(animal, Preguica):
            animal.correr() 
        else:
            animal.correr()  
    
    print("\n--- Teste Classe Veterinario ---")
    veterinario = Veterinario()
    
    for animal in animais:
        veterinario.examinar(animal)
    
    print("\n--- Teste Zoológico com 10 Jaulas ---")
    zoo = [
        Cachorro("Rex", 5),
        Cavalo("Pé-de-Pano", 10),
        Preguica("Soneca", 8),
        Cachorro("Bidu", 3),
        Cavalo("Spirit", 7),
        Preguica("Preguiça 2", 6),
        Cachorro("Totó", 4),
        Cavalo("Shadow", 9),
        Preguica("Preguiça 3", 5),
        Cachorro("Spike", 6)
    ]
    
    for i, animal in enumerate(zoo):
        print(f"\nJaula {i+1}: {animal.get_nome()}")
        animal.emitir_som()
        if isinstance(animal, Preguica):
            animal.correr()  
        else:
            animal.correr()  

if __name__ == "__main__":
    main()