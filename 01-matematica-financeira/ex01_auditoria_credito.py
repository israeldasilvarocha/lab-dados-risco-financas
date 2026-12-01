# ==========================================================
# EXERCÍCIO 01: AUDITORIA DE CRÉDITO (PRICE, SAC E RISCO)
# ==========================================================

# 1. Parâmetros de entrada da operação
valor_imovel = 300000.00
entrada = 60000.00
vp = valor_imovel - entrada       # R$ 240.000,00 (LTV 80%)
n = 240                           # Prazo em meses
i = 0.008                         # Taxa efetiva de 0,80% a.m.
encargos_mensais = 121.00         # MIP + DFI + Tarifa Adm. (1º mês)
renda_liquida = 7500.00
teto_comprometimento = 30.0       # Limite máximo de 30% da renda

# 2. Cálculos - Tabela Price
fator = (1 + i) ** n
parcela_price_base = vp * (i * fator) / (fator - 1)
parcela_price_total = parcela_price_base + encargos_mensais
comp_price = (parcela_price_total / renda_liquida) * 100

# 3. Cálculos - Tabela SAC (1º Mês)
amortizacao_sac = vp / n
juros_sac_1 = vp * i
parcela_sac_base = amortizacao_sac + juros_sac_1
parcela_sac_total = parcela_sac_base + encargos_mensais
comp_sac = (parcela_sac_total / renda_liquida) * 100

# 4. Regra de Decisão de Risco
def avaliar_risco(comprometimento, limite=teto_comprometimento):
    if comprometimento <= limite:
        return "APROVADO"
    else:
        return "ALERTA DE RISCO: COMPROMETIMENTO ACIMA DE 30%"

# 5. Relatório no Terminal
print("=== AUDITORIA DE CRÉDITO IMOBILIÁRIO ===")
print(f"Valor Financiado (VP): R$ {vp:,.2f} | Prazo: {n} meses | Taxa: {i*100:.2f}% a.m.\n")

print("--- TABELA PRICE ---")
print(f"Parcela Base:  R$ {parcela_price_base:,.2f}")
print(f"Parcela Total: R$ {parcela_price_total:,.2f} (com encargos)")
print(f"Comprometimento: {comp_price:.2f}% -> {avaliar_risco(comp_price)}\n")

print("--- TABELA SAC (1º MÊS) ---")
print(f"Parcela Base:  R$ {parcela_sac_base:,.2f}")
print(f"Parcela Total: R$ {parcela_sac_total:,.2f} (com encargos)")
print(f"Comprometimento: {comp_sac:.2f}% -> {avaliar_risco(comp_sac)}")
