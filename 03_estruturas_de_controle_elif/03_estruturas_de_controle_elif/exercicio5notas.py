#Exercício - Controle de Estoque

# Desenvolva um programa em Python que receba o nome de um produto e armazene em uma lista as quantidades vendidas nos últimos 4 meses.

# O programa deve:

# Solicitar o nome do produto.
# Receber as quantidades vendidas em cada um dos 4 meses e armazená-las em uma lista.
# Calcular a média de vendas do período.
# Receber a quantidade atual em estoque.
# Exibir o nome do produto, a média de vendas e o estoque atual.
# Classificar a situação do estoque de acordo com as regras:
# Estoque Adequado: média de vendas ≤ estoque atual.
# Estoque Baixo: média de vendas > estoque atual e estoque atual > 0.
# Produto Esgotado: estoque atual = 0.
# Apresentar a situação final do produto.


print("---controle de estoque ---")



produto=input("Digite o nome do produto :")

vendas = []



for i in range(4): 

    quant = int(input(f"Digite a quantidade vendida no {i}º mês: "))
    vendas.append(quant)

media_vendas = sum(vendas) / len(vendas)











# Solicita o nome do produto
produto = input("Digite o nome do produto: ")

# Lista para armazenar as vendas dos últimos 4 meses
vendas = []

# Recebe as quantidades vendidas nos 4 meses
for i in range(1, 5):
    qtd = int(input(f"Digite a quantidade vendida no {i}º mês: "))
    vendas.append(qtd)

# Calcula a média de vendas do período
media_vendas = sum(vendas) / len(vendas)

# Recebe a quantidade atual em estoque
estoque_atual = int(input("Digite a quantidade atual em estoque: "))

# Classifica a situação do estoque de acordo com as regras
if estoque_atual == 0:
    situacao = "Produto Esgotado"
elif media_vendas <= estoque_atual:
    situacao = "Estoque Adequado"
else:
    situacao = "Estoque Baixo"

# Exibe os resultados e a situação final
print("\n--- Resumo do Controle de Estoque ---")
print(f"Produto: {produto}")
print(f"Vendas nos últimos 4 meses: {vendas}")
print(f"Média de vendas: {media_vendas:.2f}")
print(f"Estoque atual: {estoque_atual}")
print(f"Situação do estoque: {situacao}")




