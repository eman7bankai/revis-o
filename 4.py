print("bem vindo ao conversor de temperaturas".capitalize())
escolha = 0
while True:
    print("escolha uma opção:\n1-celsius pra fahrenheit\n2-fahrenheit pra celsius\n3-sair")
    escolha = int(input(": "))
    if escolha == 1:
        valor= float(input("digite o valor em celsius: "))
        fah = (valor*9/5)+32
        print(f"{valor} em fahrenheit é {fah}")
    elif escolha == 2:
        valor= float(input("digite o valor em fahrenheit: "))
        celsius = (valor-32)*5/9
        print(f"{valor} em celsius é {celsius}")
    if escolha == 3:
        break