quilometros = int(input("Digite a distância percorrida em quilômetros: "))
dias = int(input("Digite a quantidade de dias que o carro foi alugado: "))
preco = (quilometros * 0.15) + (dias * 60)
print(f"O preço total do aluguel do carro é R${preco:.2f}.") 