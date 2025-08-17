def calcular_imposto(salario):
    aliquota = 0
    if salario >= 0 and salario <= 1100:
        aliquota = 0.05
        return salario * aliquota
    elif salario > 1100 and salario <= 2500:
        aliquota = 0.10
        return salario * aliquota
    else:
        aliquota = 0.15
        return salario * aliquota

valor_salario = int(input("Digite seu salario"))
valor_beneficio = int(input("Digite o valor total dos beneficios: "))

valor_imposto = calcular_imposto(valor_salario)

saida = valor_salario - valor_imposto + valor_beneficio

print(f"Total de {saida:.2f}")
