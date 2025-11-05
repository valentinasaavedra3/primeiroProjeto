#Outra forma de resolução
nome = input("Nome: ").upper() # .upper() para colocar em letras minúsculas; lower() para colocar em letras minúsculas
salario = float(input("Salário: ").replace(",",".")) # .replace("a","b") transforma um caracter em outro

#INSS
if salario >= 3000:
    inss = salario * 0.11
elif salario >=2000:
    inss = salario * 0.09
else:
    inss = salario * 0.08
''' Lembrar que o programa lê linha a linha em uma sequência lógica '''
#Vale
if salario>=2000:
    vale = salario * 0.06
else: 
    vale = salario * 0.05

#Bonûs
if salario >=3000:
    bonus = 300
else:
    bonus = 200

#Cargo
if salario >= 3000:
    cargo = "Acionista"
elif salario >= 2000:
    cargo = "Gerente"
else:
    cargo = "Vendedor"

salarioLiquido = salario - (inss + vale) + bonus

print(f"Nome: {nome}")
print(f"Salário: {salario:.2f}") #:.2f define quantas casas decimais haverão na resposta, "2" podendo variar de acordo com quantas casas vc quer
print(f"INSS: {inss:.2f}".replace(",","."))
print(f"Vale: {vale:.2f}".replace(",","."))
print(f"Bônus: {bonus:.2f}".replace(",","."))
print(f"Cargo: {cargo}")
print(f"Salário Líquido: {salarioLiquido:.2f}".replace(",","."))
