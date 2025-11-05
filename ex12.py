num1 = float(input("Digite um número aleatório: "))
num2 = float(input("Digite outro número aleatório: "))
simbolo = input("Escolha um simbolo de operação (+, -, *, /): ")

match simbolo:
    case "*":
        print(num1*num2)
    case "+":
        print(num1+num2)
    case "-":
        print(num1-num2)
    case "/":
        print(num1/num2)
    case _:
        print("número inválido")