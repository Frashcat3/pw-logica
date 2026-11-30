produtos = []
precos = []

while True
    produto = input("\nNome do produto (ou 'sair'):")

    if produto.lower() == "sair":
        break

    preco = float(input(f"Preço de {produto}: R$ "))
    produtos.append(produto)
    precos.append(preco)
    print(f" '{produto} adicionado!")

print("\n===== LISTA DE COMPRAS =====")

if len(produtos) == 0:
    print("Lista vazia!")
else:
    total = 0
    for i in range(len(produtos)):
        print(f"{i + 1}. {produtos[i]} - R${precos[i]:.2f}")
        total += precos[i]

    print(f"\nTotal: R$ {total:.2f}")
    print(f"Quantidade de itens: {len(produtos)}")