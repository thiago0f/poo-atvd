# Atividade - Programação Orientada a Objetos (Python)

Este projeto implementa uma série de exercícios de Programação Orientada a Objetos em Python, abrangendo os conceitos fundamentais de POO, incluindo encapsulamento, herança, polimorfismo e abstração.

## Estrutura do Projeto

### Hierarquia de Pessoas/Empregados

1. **[Pessoa.py](file:///c:/Users/Wesnei/Documents/poo-python/Pessoa.py)** - Classe base com atributos encapsulados
2. **[Fornecedor.py](file:///c:/Users/Wesnei/Documents/poo-python/Fornecedor.py)** - Subclasse de Pessoa
3. **[Empregado.py](file:///c:/Users/Wesnei/Documents/poo-python/Empregado.py)** - Subclasse de Pessoa
4. **[Administrador.py](file:///c:/Users/Wesnei/Documents/poo-python/Administrador.py)** - Subclasse de Empregado
5. **[Operario.py](file:///c:/Users/Wesnei/Documents/poo-python/Operario.py)** - Subclasse de Empregado
6. **[Vendedor.py](file:///c:/Users/Wesnei/Documents/poo-python/Vendedor.py)** - Subclasse de Empregado

### Hierarquia de Animais (Polimorfismo)

7. **[Animal.py](file:///c:/Users/Wesnei/Documents/poo-python/Animal.py)** - Classe abstrata base
8. **[Cachorro.py](file:///c:/Users/Wesnei/Documents/poo-python/Cachorro.py)** - Subclasse de Animal
9. **[Cavalo.py](file:///c:/Users/Wesnei/Documents/poo-python/Cavalo.py)** - Subclasse de Animal
10. **[Preguica.py](file:///c:/Users/Wesnei/Documents/poo-python/Preguica.py)** - Subclasse de Animal

### Classes Adicionais

- **[Veterinario.py](file:///c:/Users/Wesnei/Documents/poo-python/Veterinario.py)** - Classe para examinar animais
- **[main.py](file:///c:/Users/Wesnei/Documents/poo-python/main.py)** - Programa de teste completo

## Funcionalidades Implementadas

### Exercícios 1-6: Hierarquia de Pessoas/Empregados
- Classe Pessoa com encapsulamento e métodos getters/setters
- Classe Fornecedor com atributos adicionais e método obterSaldo()
- Classe Empregado com cálculo de salário líquido
- Classes especializadas (Administrador, Operario, Vendedor) com redefinição do método calcularSalario()

### Exercícios 7-10: Hierarquia de Animais
- Classe abstrata Animal com método abstrato emitirSom()
- Implementações específicas para Cachorro, Cavalo e Preguica
- Classe Veterinario com método examinar()
- Simulação de zoológico com 10 jaulas

## Como Executar

Para executar o programa de teste completo:

```bash
python main.py
```

## Conceitos de POO Demonstrados

1. **Encapsulamento**: Atributos privados com métodos getters e setters
2. **Herança**: Classes derivadas reutilizando e estendendo funcionalidades da classe base
3. **Polimorfismo**: Métodos sobrescritos e chamadas polimórficas
4. **Abstração**: Classe abstrata Animal definindo contrato para subclasses

## Autor

Projeto desenvolvido para atividade de Programação Orientada a Objetos.