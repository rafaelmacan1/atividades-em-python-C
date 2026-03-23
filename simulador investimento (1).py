def simulador_investimento():
    print("--- Simulador de Crescimento de Investimento ---")
    
    try:
        valor_inicial = float(input("Digite o valor inicial (R$): "))
        taxa_anual = float(input("Digite a taxa de juros anual (%): "))
        anos = int(input("Digite o número de anos: "))
        
        if valor_inicial < 0 or anos < 0:
            print("Por favor, digite valores positivos.")
            return

        # Convertendo a taxa de porcentagem para decimal (ex: 5% vira 0.05)
        taxa_decimal = taxa_anual / 100
        valor_atual = valor_inicial

        print(f"\nProjeção para {anos} anos:")
        print("-" * 30)

        for ano in range(1, anos + 1):
            # O novo valor é o valor atual + (valor atual * taxa)
            # Ou simplificadamente: valor_atual *= (1 + taxa_decimal)
            valor_atual += (valor_atual * taxa_decimal)
            
            print(f"Ano {ano}: R$ {valor_atual:,.2f}")

        print("-" * 30)
        lucro_total = valor_atual - valor_inicial
        print(f"Total acumulado: R$ {valor_atual:,.2f}")
        print(f"Lucro total: R$ {lucro_total:,.2f}")

    except ValueError:
        print("Erro: Certifique-se de digitar apenas números.")

# Executa o simulador
simulador_investimento()
