import pandas as pd

# 1. Base de operações recebidas para análise em tempo real
df = pd.DataFrame([
    {"id_op": "OP-501", "cliente": "Julia",    "renda_mensal": 5000.0,  "valor": 400.0,  "dias_abertura": 300, "device_novo": False, "hora_madrugada": False},
    {"id_op": "OP-502", "cliente": "Carlos",   "renda_mensal": 4000.0,  "valor": 6500.0, "dias_abertura": 180, "device_novo": False, "hora_madrugada": True},
    {"id_op": "OP-503", "cliente": "Marcos",   "renda_mensal": 2500.0,  "valor": 4900.0, "dias_abertura": 10,  "device_novo": True,  "hora_madrugada": True},
    {"id_op": "OP-504", "cliente": "Fernanda", "renda_mensal": 12000.0, "valor": 3000.0, "dias_abertura": 15,  "device_novo": False, "hora_madrugada": False},
    {"id_op": "OP-505", "cliente": "Rafael",   "renda_mensal": 3500.0,  "valor": 3200.0, "dias_abertura": 25,  "device_novo": True,  "hora_madrugada": False},
])

# 2. Criação das bandeiras (flags booleanas: True ou False)
df["flag_conta_nova"]  = df["dias_abertura"] <= 30
df["flag_acima_renda"] = df["valor"] > df["renda_mensal"]

# 3. Soma ponderada dos pesos de risco
df["score_risco"] = (
    (df["flag_conta_nova"] * 30) +
    (df["device_novo"] * 35) +
    (df["hora_madrugada"] * 20) +
    (df["flag_acima_renda"] * 25)
)

# 4. Classificação automática por faixa de pontuação
df["decisao"] = pd.cut(
    df["score_risco"],
    bins=[-1, 39, 69, 999],
    labels=["LIBERAR", "REVISAO_MANUAL", "BLOQUEIO_PREVENTIVO"]
)

print("=== MOTOR DE SCORE DE RISCO E DECISÃO AUTOMÁTICA ===")
colunas_exibir = ["id_op", "cliente", "valor", "renda_mensal", "score_risco", "decisao"]
print(df[colunas_exibir].to_string(index=False))
