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
    # CLI-201: movimentacao normal compatível com a renda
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

# ==============================================================================
# TODO 1: Cruzar df_movimentacoes com df_cadastro usando pd.merge()
# Dica: pd.merge(df_movimentacoes, df_cadastro, on="id_cliente", how="left")
# ==============================================================================
df_completo = # complete aqui

# ==============================================================================
# TODO 2: Agrupar por cliente e calcular metricas de movimentacao
# Agrupe por ["id_cliente", "nome", "renda_mensal"] e use .agg() para criar:
#   qtd_ops=("id_op", "count"),
#   total_movimentado=("valor", "sum"),
#   maior_op=("valor", "max")
# Nao esqueca do .reset_index() ao final!
# ==============================================================================
df_resumo = # complete aqui

# ==============================================================================
# TODO 3: Criar indicador % da renda e filtrar alertas de Smurfing PLD
# Regra de alerta:
#   - qtd_ops >= 3
#   - maior_op < 10000.00 (fracionado abaixo do teto de reporte unitario)
#   - pct_renda > 300.0 (movimentou mais de 3x a renda declarada)
# ==============================================================================
df_resumo["pct_renda"] = (df_resumo["total_movimentado"] / df_resumo["renda_mensal"]) * 100

df_alertas_pld = df_resumo[
    # complete as 3 condicoes usando & entre parenteses
]

print("=== RESUMO GERAL DE MOVIMENTACAO ===")
print(df_resumo.to_string(index=False))

print("\n=== ALERTAS PLD: SUSPEITA DE SMURFING ===")
print(df_alertas_pld.to_string(index=False))
