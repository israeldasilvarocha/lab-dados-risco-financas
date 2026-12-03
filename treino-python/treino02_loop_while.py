while True:
   print("\n--- SIMULADOR RÁDIDO (digite 0 no valor para sair) ---")
   valor = float(input("Valor total (R$): "))

   if valor == 0:
      print("Encerrando simulador. Até a próxima!")
      break

   entrada = float(input("Valor da entrada (R$): "))
   pct = (entrada / valor) * 100

   if pct > 100:
       print(f"Erro: entrada de {pct:.1f}% é maior que o valor total!")
   elif pct >= 20:
       print(f"Aprovado! Entrada de {pct:.1f}% | Saldo: R$ {valor - entrada:,.2f}")
   else:
       print(f"Atenção: entrada de {pct:.1f}% ficou abaixo de 20%.")
