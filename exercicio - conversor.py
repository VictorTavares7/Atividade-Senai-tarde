
print("================================")
print("     CONVERSOR DE UNIDADES")
print("================================")
print("Projeto de conversao de unidades")
print("Desenvolvido em Python")
print("================================")


def celsius_para_fahrenheit(C):
    return (C * 9/5) + 32


def km_para_milhas(km):
    return km * 0.621371


def kg_para_libras(kg):
    return kg * 2.20462


while True:
    print("\n===== MENU DE CONVERSAO =====")
    print("1 - Celsius para Fahrenheit")
    print("2 - Quilometros para Milhas")
    print("3 - Quilogramas para Libras")
    print("0 - Sair")

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        C = float(input("Digite a temperatura em Celsius: "))
        print(f"Resultado: {celsius_para_fahrenheit(C):.2f} Fahrenheit")

    elif opcao == "2":
        km = float(input("Digite a distancia em KM: "))
        print(f"Resultado: {km_para_milhas(km):.2f} Milhas")

    elif opcao == "3":
        kg = float(input("Digite o peso em KG: "))
        print(f"Resultado: {kg_para_libras(kg):.2f} Libras")

    elif opcao == "0":
        print("Programa encerrado!")
        break

    else:
        print("Opcao invalida! Tente novamente.")
