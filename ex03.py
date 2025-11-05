#O usuário entra com dois valores inteiros e o programa responde quem é o maior entre eles
número1 = int(input("Digite um número: "))
número2 = int(input("Digite o segundo número "))
if (número1>número2):
    print(f"o {número1} é maior que {número2}")
elif (número1==número2):
    print(f"o {número1} é igual a {número2}")
else:
    print(f"o {número2} é maior que {número1}")

