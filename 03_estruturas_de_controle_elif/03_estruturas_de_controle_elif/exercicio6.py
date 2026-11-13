
# Exercício 6  
# Crie um programa que peça ao usuário para digitar três palavras. O programa deve exibir 
# as palavras ordenadas em ordem alfabética crescente.

p1 = input("Digite a primeira palavra: ")
p2 = input("Digite a segunda palavra: ")
p3 = input("Digite a terceira palavra: ")

print("\n--- Palavras em Ordem Alfabética ---")

# Testando todas as 6 combinações possíveis de ordem entre 3 palavras
if p1 <= p2 and p2 <= p3:
    print(f"{p1}, {p2}, {p3}")
elif p1 <= p3 and p3 <= p2:
    print(f"{p1}, {p3}, {p2}")
elif p2 <= p1 and p1 <= p3:
    print(f"{p2}, {p1}, {p3}")
elif p2 <= p3 and p3 <= p1:
    print(f"{p2}, {p3}, {p1}")
elif p3 <= p1 and p1 <= p2:
    print(f"{p3}, {p1}, {p2}")
else:
    print(f"{p3}, {p2}, {p1}")


# Exercício 6 (usando vetor / lista)
# Crie um programa que peça ao usuário para digitar três palavras. O programa deve exibir 
# as palavras ordenadas em ordem alfabética crescente.

# Cria um vetor (lista) vazio
palavras = []

# Pede as 3 palavras e adiciona cada uma no vetor usando .append()
palavras.append(input("Digite a primeira palavra: "))
palavras.append(input("Digite a segunda palavra: "))
palavras.append(input("Digite a terceira palavra: "))

# Ordena o vetor em ordem alfabética crescente
palavras.sort()

print("\n--- Palavras em Ordem Alfabética ---")
print(f"{palavras[0]}, {palavras[1]}, {palavras[2]}")