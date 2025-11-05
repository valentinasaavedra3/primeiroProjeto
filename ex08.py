nome = input("Digite seu nome: ")
salario = float(input("Digite seu salário: "))
if(salario<2000):
    d = (salario - (salario*0.08))
elif(salario>=3000):
    d = (salario - (salario*0.09))
elif(salario>=2000):
    d = (salario - (salario*0.11))
if(salario>=2000):
    v = (d - (d*0.06))
else:
    v = (d - (d*0.05))
if(salario>=3000):
    b = (v+300)
else:
    b = (v+200)
if(salario>=3000):
    c = ("Acionista")
elif(salario>=2000):
    c = ("Gerente")
elif(salario<2000):
    c = ("Vendedor")
print(f"Parabéns, {nome}! O seu cargo é: {c}. Seu salário líquido é de {v}, com a bonificação, o total é de {b}")