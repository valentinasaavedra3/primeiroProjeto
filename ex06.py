media = float(input("Qual foi a sua média? "))
if(media>=7):
    s = "Aprovado"
elif(media >=5):
    s = "Recuperação"
else:
    s = "Reprovado" 
print("Média: ",media)
print("Situação: ",s)  