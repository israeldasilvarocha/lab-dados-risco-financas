import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE transferencias (
    id_tx INTEGER PRIMARY KEY,
    data_op TEXT,
    origem TEXT,
    destino TEXT,
    valor REAL
)
""")

dados = [
    (1, "2026-12-02", "EMP-ALFA",    "FORN-BETA",   8000.00),
    (2, "2026-12-02", "FORN-BETA",   "TRANSP-GAMA", 3200.00),
    (3, "2026-12-02", "TRANSP-GAMA", "POSTO-DELTA", 1100.00),
    (4, "2026-12-02", "CONTA-X",     "CONTA-Y",    15000.00),
    (5, "2026-12-02", "CONTA-Y",     "CONTA-Z",    14800.00),
    (6, "2026-12-02", "CONTA-Z",     "CONTA-X",    14500.00),
]

cursor.executemany("INSERT INTO transferencias VALUES (?, ?, ?, ?, ?)", dados)
conn.commit()

query_triangulacao = """
SELECT
    t1.data_op,
    t1.origem  AS ponto_partida,
    t1.destino AS intermediario_1,
    t2.destino AS intermediario_2,
    t3.destino AS retorno_final,
    t1.valor   AS valor_inicial,
    t3.valor   AS valor_retornado
FROM transferencias t1
JOIN transferencias t2
  ON t1.destino = t2.origem
 AND t1.data_op = t2.data_op
JOIN transferencias t3
  ON t2.destino = t3.origem
 AND t2.data_op = t3.data_op
WHERE t3.destino = t1.origem
  AND t1.id_tx < t2.id_tx
  AND t2.id_tx < t3.id_tx
"""

print("=== ALERTA PLD: TRIANGULAÇÃO / LAVAGEM CIRCULAR DETECTADA ===")
for linha in cursor.execute(query_triangulacao):
    data, p1, p2, p3, p4, v_ini, v_fim = linha
    print(f"[{data}] Ciclo: {p1} -> {p2} -> {p3} -> {p4} | Saiu: R$ {v_ini:,.2f} | Voltou: R$ {v_fim:,.2f}")

conn.close()
