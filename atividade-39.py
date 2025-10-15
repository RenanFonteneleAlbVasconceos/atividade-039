# Sistema de Pedidos Online
# Peça o valor total do pedido e o método de entrega: "retirada" ou "entrega".

# Se for entrega e o valor for menor que R$ 50, cobre taxa de R$ 10.

# Caso contrário, o frete é grátis.
# Mostre o valor final a pagar.

valor = int(input("Qual o valor do pedido? "))
entrega = input("Você irá retirar ou será por meio da entrega? ")
if entrega == "entrega" and valor <50:
    pagamento = valor + 10
    print(f"Você terá que pagar {pagamento} reais.")
else:
    pagamento = valor
    print(f"Você terá que pagar {pagamento} reais.")


