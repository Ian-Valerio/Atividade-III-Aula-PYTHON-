valor = float(input("Digite o valor da compra: R$ "))

if valor > 500:
    desc = valor * 0.10
    VF = valor - desc
    print(f"Desconto: R$ {desc:.2f}")
    print(f"Valor final: R$ {VF:.2f}")
else:
    print("Não há desconto.")
    print(f"Valor final: R$ {valor:.2f}")