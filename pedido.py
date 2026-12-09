
def calcular_total(preco, frete=0, desconto=0):
    return preco + frete - desconto
print("Total final:", calcular_total(100, frete=20, desconto=15))

