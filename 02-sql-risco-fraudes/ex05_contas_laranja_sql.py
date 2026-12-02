import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE contas (
    id_conta TEXT PRIMARY KEY,
    titular TEXT,
    dias_abertura INTEGER,
    perfil_declarado TEXT
)
""")

cursor.execute("""
CREATE TABLE movimentos (
    id_mov INTEGER PRIMARY KEY,
    id_conta TEXT,
    tipo TEXT,
    origem_destino TEXT,
    valor REAL
)
""")

contas = [
    ("CTA-01", "Ana Paula Silva",  420, "Assalariada"),
    ("CTA-02", "Lucas Ferreira",    12, "Estudante"),
    ("CTA-03", "Comercio Alfa ME", 800, "Comercio"),
    ("CTA-04", "Mariana Costa",     18, "Autonoma"),
]

movimentos = [
    (1,  "CTA-01", "ENTRADA", "EMP-PAGADORA",  4500.00),
    (2,  "CTA-01", "SAIDA",   "MERCADO-01",     300.00),
    (3,  "CTA-01", "SAIDA",   "FARMACIA-02",    450.00),
    (4,  "CTA-02", "ENTRADA", "VITIMA-A",      2500.00),
    (5,  "CTA-02", "ENTRADA", "VITIMA-B",      3000.00),
    (6,  "CTA-02", "ENTRADA", "VITIMA-C",      2800.00),
    (7,  "CTA-02", "ENTRADA", "VITIMA-D",      1700.00),
    (8,  "CTA-02", "SAIDA",   "CONTA-MESTRE",  9800.00),
    (9,  "CTA-03", "ENTRADA", "CLIENTE-1",     5000.00),
    (10, "CTA-03", "ENTRADA", "CLIENTE-2",     4000.00),
    (11, "CTA-03", "ENTRADA", "CLIENTE-3",     6000.00),
    (12, "CTA-03", "SAIDA",   "FORNECEDOR-1",  7000.00),
    (13, "CTA-04", "ENTRADA", "VITIMA-X",      4000.00),
    (14, "CTA-04", "ENTRADA", "VITIMA-Y",      3500.00),
    (15, "CTA-04", "ENTRADA", "VITIMA-Z",      4500.00),
    (16, "CTA-04", "SAIDA",   "CONTA-DEST-99", 11500.00),
]

cursor.executemany("INSERT INTO contas VALUES (?, ?, ?, ?)", contas)
cursor.executemany("INSERT INTO movimentos VALUES (?, ?, ?, ?, ?)", movimentos)
conn.commit()

query_contas_laranja = """
SELECT
    c.id_conta,
    c.titular,
    c.dias_abertura,
    COUNT(DISTINCT CASE WHEN m.tipo = 'ENTRADA' THEN m.origem_destino END) AS qtd_remetentes,
    SUM(CASE WHEN m.tipo = 'ENTRADA' THEN m.valor ELSE 0 END) AS total_entrada,
    SUM(CASE WHEN m.tipo = 'SAIDA' THEN m.valor ELSE 0 END) AS total_saida
FROM contas c
JOIN movimentos m ON c.id_conta = m.id_conta
GROUP BY c.id_conta, c.titular, c.dias_abertura
HAVING c.dias_abertura <= 30
   AND qtd_remetentes >= 3
   AND total_saida >= total_entrada * 0.90
"""

print("=== ALERTA PLD/FRAUDE: SUSPEITA DE CONTA LARANJA (PASS-THROUGH) ===")
for linha in cursor.execute(query_contas_laranja):
    id_conta, titular, dias, remetentes, entrada, saida = linha
    pct_esvaziamento = (saida / entrada) * 100
    print(
        f"{id_conta} | {titular} ({dias}d) | Remetentes: {remetentes} | "
        f"Entrada: R$ {entrada:,.2f} | Saída: R$ {saida:,.2f} ({pct_esvaziamento:.1f}%)"
    )

conn.close()
