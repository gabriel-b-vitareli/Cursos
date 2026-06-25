import random

alunos = []
for c in range(0, 4):
    nome = str(input('Digite o nome do aluno: '))
    alunos.append(nome)

ordem = random.shuffle(alunos)
print(f'A ordem de apresentação será: {alunos}')