n1 = float(input("digite o primeiro número: "))
n2 = float(input("digite o segundo número: "))
operacao = input("digite a operação (+, -, *, /): ")

if operacao == "+":
    resultado = n1 + n2
    print("Resultado:", resultado)
elif operacao == "-":
    resultado = n1 - n2
    print("Resultado:", resultado)
elif operacao == "*":
    resultado = n1 * n2
    print("Resultado:", resultado)
elif operacao == "/":
    if n2 != 0:
        resultado = n1 / n2
        print("Resultado:", resultado)
    else:
        print("Erro: não é possível dividir por zero.")
else:
    print("Erro: operação inválida.")