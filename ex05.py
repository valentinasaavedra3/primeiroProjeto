#Desconto de produto
Preço = float(input("Quanto custa o produto? "))
if (Preço<=100):
    print(f"você recebeu 10% de desconto, o valor ficou em {Preço - (Preço*0.1)}")
if (Preço>200):
    print(f"você recebeu 20% de desconto, o valor ficou em {Preço - (Preço*0.2)}")