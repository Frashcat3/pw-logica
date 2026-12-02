nome1 = input("Nome do 1º produto: ")
preco1 = float(input(f"Preço de {nome1}: R$ "))
qtd1 = int(input(f"Quantidade de {nome1}: "))
total1 = preco1 * qtd1

nome2 = input("Nome do 2º produto: ")
preco2 = float(input(f"Preço de {nome2}: R$ "))
qtd2 = int(input(f"Quantidade de {nome2}: "))
total2 = preco2 * qtd2 

nome3 = input("Nome do 3º produto: ")
preco3 = float(input(f"Preço de {nome3}: R$ "))
qtd3 = int(input(f"Quantidade de {nome3}: "))
total3 = preco3 * qtd3

total_compra = total1 + total2 + total3
print("\n--- RESUMO DA COMPRA ---")
print(f"{nome1} ({qtd1} x ): R$ {total1:.2f}")
print(f"{nome2} ({qtd2} x ): R$ {total2:.2f}")
print(f"{nome3} ({qtd3} x ): R$ {total3:.2f}")
print(f"\nValor total de toda a compra: R$ {total_compra:.2f}")