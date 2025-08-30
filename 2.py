total = 0 
for c in range(1,4):
    nota = int(input(f"digite sua {c}* nota: "))
    total+=nota
if total/3 >= 7:
    print("aprovado")    
elif total/3 < 7 and total/3 >=4:
    print("reposição")
elif total/3 < 4:
    print("recuperação")    