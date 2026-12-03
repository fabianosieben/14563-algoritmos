#05 - exercLacoWhile2.py
# Enunciado
# Crie um algoritmo que solicite um número inteiro positivo ao usuário.

# Enquanto o usuário informar um número negativo, o sistema deve solicitar novamente.

# Quando um número positivo for informado, exiba sua tabuada de 1 a 10.

print('-'*15)
print("|---tabuada---|")
print('-'*15)
 
numero=int (input( " digite um numero inteiro positvo para ver sua tabuada :"))

while numero < 0 :
    print (" \nNumero inválido ! Digite um valor positivo :")
    numero=int (input( " digite um numero inteiro positvo para ver sua tabuada :"))
print(f"\ntabuada do {numero}")
multiplicador = 1

while multiplicador <= 10:
    resultado = numero * multiplicador 
    print (f"{numero} * {multiplicador} = {resultado}")
    multiplicador += 1


# Em Python, a "melhor" solução (mais profissional, legível e segura — ou seja, **pythônica** e alinhada ao PEP 8) separa as responsabilidades do código em **funções**, protege o programa contra erros de digitação (como o usuário digitar letras em vez de números) e usa cada estrutura no seu melhor papel.

# Abaixo está o padrão considerado ideal no dia a dia:

# ```python
# def ler_inteiro_positivo() -> int:
#     """Solicita ao usuário um número inteiro positivo até que seja válido."""
#     while True:
#         try:
#             numero = int(input("Digite um número inteiro positivo: "))
#             if numero > 0:
#                 return numero
#             print("Erro: o número deve ser maior que zero.")
#         except ValueError:
#             print("Erro: digite apenas números inteiros válidos.")


# def exibir_tabuada(numero: int) -> None:
#     """Exibe a tabuada de 1 a 10 de um número inteiro."""
#     print(f"\nTabuada do {numero}:")
#     for multiplicador in range(1, 11):
#         print(f"{numero} x {multiplicador:2} = {numero * multiplicador}")


# def main() -> None:
#     numero = ler_inteiro_positivo()
#     exibir_tabuada(numero)


# if __name__ == "__main__":
#     main()

# ```

# ---

# ### Por que essa é a melhor abordagem?

# * **Separação de responsabilidades (Funções):** Em vez de misturar leitura de dados com exibição na tela, cada função faz uma única tarefa bem definida (`ler_inteiro_positivo` e `exibir_tabuada`), facilitando testes e reaproveitamento.


# * **Proteção contra falhas (`try / except ValueError`):** Nas versões anteriores, se o usuário digitasse `"abc"` ou apertasse Enter vazio, o programa quebrava com um erro. O bloco `try/except` captura entradas não numéricas com elegância.


# * **Saída limpa com `return`:** Dentro de uma função, o `return` já encerra o `while True` e devolve o valor validado de uma só vez, dispensando variáveis extras de controle (*flags*) ou `break`.


# * **`for` com `range()` para a tabuada:** Como o intervalo de 1 a 10 é fixo e conhecido, `for multiplicador in range(1, 11)` é mais conciso e elimina o risco de esquecer o incremento (`+= 1`).


# * **Alinhamento visual (`{multiplicador:2}`):** Reserva 2 espaços para o multiplicador, deixando o `10` alinhado com os números de `1` a `9` na saída do terminal.
# * **Boas práticas de estilo (PEP 8):** Nomes em `snake_case`, anotações de tipo (`-> int`, `-> None`), docstrings explicativas e o bloco `if __name__ == "__main__":` para permitir que o arquivo seja importado sem executar automaticamente.



# (Nota: Caso não queira usar laços de forma alguma — nem `while` nem `for` —, a validação seria feita por **recursividade**, chamando a própria função novamente em caso de erro, e a tabuada com `print("\n".join(f"{n} x {i} = {n*i}" for i in range(1, 11)))`. Porém, para entradas de usuário em Python, o `while True` dentro de uma função é sempre preferível à recursão para evitar limite de pilha de chamadas.)