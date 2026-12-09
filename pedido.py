def calcular_total(preco, desconto=0):
    return preco - desconto
print("Total com cupom:", calcular_total(100, desconto=15))
