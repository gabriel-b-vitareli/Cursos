import random

alunos = []
for c in range(0, 4):
    nome = str(input('Digite o nome do aluno: '))
    alunos.append(nome)

sorteado = random.choice(alunos)
print(f'O aluno sorteado foi: {sorteado}')