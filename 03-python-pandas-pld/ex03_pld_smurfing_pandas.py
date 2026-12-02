import pandas as pd

# 1. Base cadastral (KYC - Know Your Customer)
df_cadastro = pd.DataFrame([
    {"id_cliente": "CLI-201", "nome": "Carlos Mendes",   "renda_mensal": 6500.00},
    {"id_cliente": "CLI-202", "nome": "Marcos Vinicius", "renda_mensal": 3200.00},
    {"id_cliente": "CLI-203", "nome": "Fernanda Lima",   "renda_mensal": 25000.00},
    {"id_cliente": "CLI-204", "nome": "Roberto Alves",   "renda_mensal": 1500.00},
])

# 2. Base transacional do dia (depositos e transferencias)
df_movimentacoes = pd.DataFrame([
    # CLI-201: movimentacao normal compativel com a renda
    {"id_op": 101, "id_cliente": "CLI-201", "valor": 1200.00},
    {"id_op": 102, "id_cliente": "CLI-201", "valor": 850.00},
    # CLI-202: 4 operacoes logo abaixo de R$ 10 mil (smurfing)
    {"id_op": 103, "id_cliente": "CLI-202", "valor": 9500.00},
    {"id_op": 104, "id_cliente": "CLI-202", "valor": 9800.00},
    {"id_op": 105, "id_cliente": "CLI-202", "valor": 9200.00},
    {"id_op": 106, "id_cliente": "CLI-202", "valor": 8900.00},
    # CLI-203: operacao unica alta, mas dentro da renda mensal
    {"id_op": 107, "id_cliente": "CLI-203", "valor": 18000.00},
    # CLI-204: 3 depositos fracionados somando 9x a renda declarada
    {"id_op": 108, "id_cliente": "CLI-204", "valor": 4500.00},
    {"id_op": 109, "id_cliente": "CLI-204", "valor": 4800.00},
    {"id_op": 110, "id_cliente": "CLI-204", "valor": 4200.00},
])

# 3. Cruzamento transacional x cadastro (LEFT JOIN)
df_completo = pd.merge(df_movimentacoes, df_cadastro, on="id_cliente", how="left")

# 4. Agregacao por cliente (GROUP BY)
df_resumo = (
    df_completo
    .groupby(["id_cliente", "nome", "renda_mensal"])
    .agg(
        qtd_ops=("id_op", "count"),
        total_movimentado=("valor", "sum"),
        maior_op=("valor", "max")
    )
    .reset_index()
)

# 5. Indicador de comprometimento vs. renda e filtro de Smurfing PLD
df_resumo["pct_renda"] = (df_resumo["total_movimentado"] / df_resumo["renda_mensal"]) * 100

df_alertas_pld = df_resumo[
    (df_resumo["qtd_ops"] >= 3) &
    (df_resumo["maior_op"] < 10000.00) &
    (df_resumo["pct_renda"] > 300.0)
]

print("=== RESUMO GERAL DE MOVIMENTACAO ===")
print(df_resumo.to_string(index=False))

print("\n=== ALERTAS PLD: SUSPEITA DE SMURFING ===")
print(df_alertas_pld.to_string(index=False))
