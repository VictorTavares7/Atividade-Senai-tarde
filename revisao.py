

nome = "Ana"
idade = 20
nota = 9.8
aprovado = True

print(f"nome: {nome}, idade: {idade}, nota: {nota}, situação: {aprovado}")

x = 1
x = x + 2
x += 2

if nota > 6:
    print("Aprovado")
elif nota >= 4:
    print("Recuperação")
else:
    print("Reprovado")

for i in range(1, 11):
    if i == 5:
        continue
    print(f"5 x {i} = {5 * i}")

soma = 0
while soma < 100:
    n = int(input("Digite o valor pra somar: "))
    soma += n
    print("soma total:", soma)

print("Exercício 1 - Par ou Ímpar")

numero = int(input("Digite um número inteiro: "))

if numero % 2 == 0:
    print("Par")
else:
    print("Ímpar")

print("Exercício 2 - Múltiplos de 3")

for i in range(1, 51):
    if i % 3 == 0:
        print(i)

print("Exercício 3 - Leia 4 notas")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))

media = (nota1 + nota2 + nota3 + nota4) / 4

print("Média:", media)

if media >= 7:
    print("Aprovado")
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado")

