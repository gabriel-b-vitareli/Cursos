valor = int(input("Digite o valor para ver sua tabuada: "))
print('—' * 12)
for i in range(1, 11):
    print(f"{valor} x {i} = {valor * i}")
print('—' * 12)