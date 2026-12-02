# ==============================================================================
# EXERCÍCIO 04: VPL (NPV) E TIR (IRR) PARA FLUXOS IRREGULARES EM PYTHON PURO
# Equivalente a CF0 / CFj (HP 12c), FLUXO (HP 17BII) e CASH (Casio FC-200V)
# ==============================================================================

# Índice 0 = CF0 (-100.000,00); Índices 1 a 5 = CF1 a CF5
fluxos = [-100000.00, 0.00, 25000.00, 25000.00, 30000.00, 35000.00]
taxa_desconto = 0.015  # 1,50% a.m. (TMA / custo de oportunidade)

# ------------------------------------------------------------------------------
# TODO 1: Complete a função calcular_vpl(taxa, lista_fluxos)
# Fórmula: VPL = soma de cf / ((1 + taxa) ** t) para cada período t
# Dica: enumerate(lista_fluxos) entrega (t, cf) -> t=0 é CF0, t=1 é CF1, etc.
# ------------------------------------------------------------------------------
def calcular_vpl(taxa, lista_fluxos):
    vpl = 0.0
    for t, cf in enumerate(lista_fluxos):
        # Escreva abaixo a linha que soma o valor presente de cf na variável vpl
        vpl += cf / ((1 + taxa) ** t)
    return vpl

# ------------------------------------------------------------------------------
# TODO 2: Complete a regra de decisão dentro da busca binária (Método da Bissecção)
# É assim que a HP 12c e a HP 17BII encontram a TIR: testam taxas até VPL = 0.
# Se vpl_meio > 0, significa que a taxa testada ainda está baixa -> suba taxa_min.
# Caso contrário, a taxa testada passou do ponto -> reduza taxa_max.
# ------------------------------------------------------------------------------
def calcular_tir(lista_fluxos):
    taxa_min = 0.0   # 0% a.m.
    taxa_max = 1.0   # 100% a.m.

    for _ in range(100):  # 100 iterações garantem precisão de mais de 15 casas decimais
        taxa_meio = (taxa_min + taxa_max) / 2
        vpl_meio = calcular_vpl(taxa_meio, lista_fluxos)

        # Complete o if / else abaixo atualizando taxa_min ou taxa_max:
        if vpl_meio > 0:
            taxa_min = taxa_meio
        else:
            taxa_max = taxa_meio

    return (taxa_min + taxa_max) / 2

# 3. Execução e auditoria dos resultados
vpl_resultado = calcular_vpl(taxa_desconto, fluxos)
tir_resultado = calcular_tir(fluxos)

print("=== AUDITORIA DE FLUXO DE CAIXA IRREGULAR ===")
print(f"Fluxos (CF0 a CF5): {fluxos}")
print(f"Taxa de Desconto:   {taxa_desconto * 100:.2f}% a.m.\n")
print(f"VPL (NPV): R$ {vpl_resultado:,.2f}")
print(f"TIR (IRR): {tir_resultado * 100:.2f}% a.m. ({tir_resultado * 100:.4f}%)")

if vpl_resultado > 0 and tir_resultado > taxa_desconto:
    print("STATUS: OPERAÇÃO VIÁVEL (VPL positivo e TIR acima da taxa mínima)")
else:
    print("STATUS: OPERAÇÃO INVIÁVEL")
