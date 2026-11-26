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

print("-" * 30)
print("|----controle de estoque ----|")
print("-" * 30)

produto=input("\nDigite o nome do produto :")

vendas = []


for i in range(4): 

    quant = int(input(f"Digite a quantidade vendida no {i+1}º mês: "))
    vendas.append(quant) # append add valor ao final do vetor telefone

# Recebe a quantidade atual em estoque

estoque_atual = int(input("Digite a quantidade atual em estoque: "))

media_vendas = sum(vendas) / len(vendas)

# total_vendas =sum(vendas)
# maior_venda = max(vendas)
# menor_venda = min(vendas)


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




