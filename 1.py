
num = int(input("digite um numero inteiro: "))
print(f"numeros pares ate {num}: ")
for c in range(1, num+1):
    if c % 2 == 0:
        print(c, end=" ")
print(f"\nnumeros impares até {num}: ")
for c in range(1, num+1):
    if c % 2 != 0:
        print(c, end=" ")        