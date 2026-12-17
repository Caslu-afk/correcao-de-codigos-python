"""
Calculadora
Objetivo: trabalhar com funções, parâmetros e retorno.
"""
# Código com erro

# def somar(numero1, numero2):
#     resultado = numero1 - numero2
#     print(resultado)

# def multiplicar(numero1, numero2):
#     resultado = numero1 * numero2
#     return resultado

# valor1 = int(input("Digite o primeiro número: "))
# valor2 = int(input("Digite o segundo número: "))

# total = somar(valor1)

# print(f"Resultado da soma: {total}")

valor1 = int(input("Digite o primeiro número: "))
valor2 = int(input("Digite o segundo número: "))


def somar(valor1, valor2):
    return valor1 + valor2


def multiplicar(valor1, valor2):
    return valor1 * valor2


total_soma = somar(valor1, valor2)
total_multiplicacao = multiplicar(valor1, valor2)

print(f"""
A soma entre {valor1} + {valor2} é = {total_soma}
A multiplicaão entre {valor1} X {valor2} é = {total_multiplicacao}
""")
