prova1 = float(input("Nota da primeira prova: "))
prova2 = float(input("Nota da segunda prova: "))
prova3 = float(input("Nota da terceira prova: "))
media = float(prova1+prova2+prova3)/3
if(media>=7):
    s = "Aprovado"
elif(media >=5):
    s = "Recuperação"
else:
    s = "Reprovado" 
print("Média: ",media)
print("Situação: ",s)  