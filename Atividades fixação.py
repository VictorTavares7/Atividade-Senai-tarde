print("Exercício 1 - Saudação")

def saudar(nome, periodo="dia"):
    return f"Bom {periodo}, {nome}!"

nome = input("Digite seu nome: ")
periodo = input("Digite o período (dia, tarde ou noite): ")

print(saudar(nome, periodo))


print("Exercício 2 - Calcular desconto")

def calcular_desconto(valor, desconto):
    resultado = valor - (valor * desconto / 100)
    return resultado

valor1 = calcular_desconto(100, 10)
valor2 = calcular_desconto(200, 20)
valor3 = calcular_desconto(150, 15)

print(f"Produto 1: R$ {valor1:.2f}")
print(f"Produto 2: R$ {valor2:.2f}")
print(f"Produto 3: R$ {valor3:.2f}")


print("Exercício 3 - Avaliar média")

def avaliar_media(nome, nota1, nota2, nota3, nota4):
    media = (nota1 + nota2 + nota3 + nota4) / 4

    if media >= 6:
        situacao = "Aprovado"
    elif media >= 4:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"

    return f"{nome} - Média: {media:.2f} - {situacao}"

nome = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))

print(avaliar_media(nome, nota1, nota2, nota3, nota4))


print("Exercício 4 - Contar vogais")

def contar_vogais(texto):
    vogais = "aeiou"
    quantidade = 0
    texto = texto.lower()

    for letra in texto:
        if letra in vogais:
            quantidade += 1

    return quantidade

texto = input("Digite uma palavra ou frase: ")

print("Quantidade de vogais:", contar_vogais(texto))


print("Exercício 5 - Filtrar números pares")

def filtrar_pares(lista):
    pares = []

    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)

    return pares

numeros = [1, 4, 7, 10, 13, 16]

print("Números pares:", filtrar_pares(numeros))


print("Exercício 6 - Calcular frete")

def calcular_frete(valor, regiao):
    if valor >= 200:
        return 0.0
    elif regiao == "SE":
        return 15.0
    elif regiao == "S" or regiao == "CO":
        return 20.0
    elif regiao == "NE" or regiao == "N":
        return 30.0
    else:
        return 0.0

valor = float(input("Digite o valor da compra: R$ "))
regiao = input("Digite a região (SE, S, CO, NE ou N): ").upper()

frete = calcular_frete(valor, regiao)

print(f"Valor do frete: R$ {frete:.2f}")


print("Exercício 7 - Atingir meta")

def atingir_meta(meta):
    saldo = 0
    semanas = 0

    while saldo < meta:
        deposito = float(input("Quanto deseja depositar nesta semana? R$ "))

        if deposito <= 0:
            print("Digite um valor maior que zero.")
            continue

        saldo += deposito
        semanas += 1

        print(f"Saldo atual: R$ {saldo:.2f}")

    return semanas

meta = float(input("Digite o valor da sua meta: R$ "))

semanas = atingir_meta(meta)

print("Meta alcançada!")
print("Semanas necessárias:", semanas)


print("Exercício 8 - Registrar produtos")

def registrar_produtos():
    precos = []

    while True:
        entrada = input("Digite o preço do produto ou 'parar' para finalizar: ")

        if entrada.lower() == "parar":
            break

        preco = float(entrada)
        precos.append(preco)

    return precos


print("Exercício 9 - Calcular total da compra")

def calcular_total(lista_precos):
    total = 0

    for preco in lista_precos:
        total += preco

    if total > 100:
        total = total - (total * 10 / 100)

    return total

produtos = registrar_produtos()

total = calcular_total(produtos)

print(f"Total da compra: R$ {total:.2f}")