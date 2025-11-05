fruta = input("Escolha a fruta: ").upper()
match fruta:
    case "MACA":
        print("é uma maça")
    case "BANANA":
        print("é uma banana")
    case _:
        print("Outra fruta")
