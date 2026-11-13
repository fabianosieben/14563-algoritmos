numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

if numero1 > numero2:
    print(f" {numero1} é MAIOR que {numero2}.")
elif numero1 < numero2:
    print(f" {numero1} é MENOR que {numero2}.")
else:
    print(f"Os números são IGUAIS.")

if numero1 != numero2:
    print(f"Os números são DIFERENTES.")

if numero1 >= numero2:
    print(f"{numero1} é MAIOR OU IGUAL a {numero2}.")

if numero1 <= numero2:
    print(f"{numero1} é MENOR OU IGUAL a {numero2}.")
