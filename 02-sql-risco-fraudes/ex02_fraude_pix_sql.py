import sqlite3

# 1. Conecta a um banco SQLite em memoria e cria a tabela de transacoes
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE transacoes_pix (
    id_tx INTEGER PRIMARY KEY,
    id_cliente TEXT,
    data_hora TEXT,
    valor REAL,
    device_id TEXT,
    cidade_uf TEXT
)
""")

# 2. Massa de dados sinteticos (comportamento normal vs. ataque na madrugada)
dados = [
    (1, "CLI-101", "2026-11-30 10:15:00", 350.00,  "DEV-SAMSUNG-A54", "Mogi das Cruzes/SP"),
    (2, "CLI-101", "2026-11-30 14:40:00", 120.00,  "DEV-SAMSUNG-A54", "Mogi das Cruzes/SP"),
    (3, "CLI-102", "2026-11-30 09:05:00", 1800.00, "DEV-IPHONE-13",   "Sao Paulo/SP"),
    (4, "CLI-102", "2026-11-30 18:20:00", 450.00,  "DEV-IPHONE-13",   "Sao Paulo/SP"),
    (5, "CLI-103", "2026-11-30 11:30:00", 900.00,  "DEV-MOTO-G75",    "Suzano/SP"),
    # --- Padrao suspeito no CLI-101 (troca de aparelho + rajada na madrugada) ---
    (6, "CLI-101", "2026-12-01 02:11:00", 4800.00, "DEV-XIAOMI-UNK",  "Guarulhos/SP"),
    (7, "CLI-101", "2026-12-01 02:14:00", 4950.00, "DEV-XIAOMI-UNK",  "Guarulhos/SP"),
    (8, "CLI-101", "2026-12-01 02:19:00", 4200.00, "DEV-XIAOMI-UNK",  "Guarulhos/SP"),
    # --- Outro cliente com movimentacao alta diurna (nao deve cair na regra da madrugada) ---
    (9, "CLI-103", "2026-12-01 13:10:00", 6500.00, "DEV-MOTO-G75",    "Suzano/SP"),
]

cursor.executemany("INSERT INTO transacoes_pix VALUES (?, ?, ?, ?, ?, ?)", dados)
conn.commit()

# 3. Alerta 1: Rajada na madrugada (00h as 05h59)
query_madrugada = """
SELECT
    id_cliente,
    COUNT(*) AS qtd_transacoes,
    SUM(valor) AS valor_total
FROM transacoes_pix
WHERE strftime('%H', data_hora) BETWEEN '00' AND '05'
GROUP BY id_cliente
HAVING COUNT(*) >= 2 AND SUM(valor) > 5000.00
"""

print("=== ALERTA 1: RAJADA NA MADRUGADA ===")
for linha in cursor.execute(query_madrugada):
    print(linha)

# 4. Alerta 2: Window Function com LAG() para troca de aparelho (ATO)
query_troca_device = """
WITH historico_devices AS (
    SELECT
        id_tx,
        id_cliente,
        data_hora,
        valor,
        device_id AS device_atual,
        LAG(device_id) OVER (PARTITION BY id_cliente ORDER BY data_hora) AS device_anterior
    FROM transacoes_pix
)
SELECT *
FROM historico_devices
WHERE device_anterior IS NOT NULL
  AND device_atual != device_anterior
"""

print("\n=== ALERTA 2: TROCA DE DISPOSITIVO (ATO) ===")
for linha in cursor.execute(query_troca_device):
    print(linha)

conn.close()
