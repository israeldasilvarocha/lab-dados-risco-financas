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

# ==============================================================================
# TODO 1: Escreva a query SQL para detectar rajadas na madrugada (00h as 05h59)
# Regra: agrupar por id_cliente, filtrar horario entre '00' e '05', e retornar
# apenas clientes com 2 ou mais transacoes e soma total > 5000.00.
# Dica SQLite: use strftime('%H', data_hora) BETWEEN '00' AND '05'
# ==============================================================================
query_madrugada = """
SELECT 
    -- complete as colunas (id_cliente, COUNT(*), SUM(valor))
FROM transacoes_pix
WHERE -- 
GROUP BY -- complete o agrupamento
HAVING -- complete o filtro de quantidade e valor total
"""

print("=== ALERTA 1: RAJADA NA MADRUGADA ===")
for linha in cursor.execute(query_madrugada):
    print(linha)

# ==============================================================================
# TODO 2: Escreva uma Window Function com LAG() para flagrar troca de aparelho
# Regra: comparar o device_id atual com o device_id anterior do mesmo cliente
# ordenado por data_hora, retornando apenas onde houve mudanca de dispositivo.
# ==============================================================================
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
WHERE -- complete a condicao para pegar apenas onde device_anterior nao e nulo
      -- e device_atual != device_anterior
"""

print("\n=== ALERTA 2: TROCA DE DISPOSITIVO (ATO) ===")
for linha in cursor.execute(query_troca_device):
    print(linha)

conn.close()
