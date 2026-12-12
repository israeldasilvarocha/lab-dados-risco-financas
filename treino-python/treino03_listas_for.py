propostas = []

while True:
    valor = float(input("Valor da proposta (0 para sair): "))

    if valor == 0:
        break

    propostas.append(valor)
    print(f"Registrado! Total de itens: {len(propostas)}")

print("\n--- LISTA DE PROPOSTAS ---")
for p in propostas:
    print(f"- R$ {p:,.2f}")

if len(propostas) > 0:
    total = sum(propostas)
    media = total / len(propostas)
    print(f"\nSoma: R$ {total:,.2f} | Média: R$ {media:,.2f}")
