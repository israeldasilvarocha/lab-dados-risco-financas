nome = input("israel rocha: ")
valor = float(input("Valor total (R$): "))
entrada = float(input("Valor de entrada (R$): "))

saldo = valor - entrada
pct = (entrada / valor) * 100

print(f"\nResultado para {nome}: saldo de R$ {saldo:,.2f}")

if pct >= 20:
    print(f"Aprovado! Entrada de {pct:.1f}% atingiu o minimo.")
else:
    print(f"Atenção: entrada de {pct:.1f}% ficou abaixo de 20%.")
