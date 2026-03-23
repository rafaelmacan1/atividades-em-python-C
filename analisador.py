def estatisticas_numeros():
    # Inicialização das variáveis (contadores e acumuladores)
    total_digitados = 0
    positivos = 0
    negativos = 0
    soma_total = 0

    print("--- Analisador de Números ---")
    print("Digite os números desejados (ou '0' para encerrar):")

    while True:
        try:
            num = float(input("Digite um número: "))

            # Condição de parada: o número 0 não entra nas estatísticas
            if num == 0:
                break

            # Atualização das estatísticas
            total_digitados += 1
            soma_total += num

            if num > 0:
                positivos += 1
            else:
                negativos += 1

        except ValueError:
            print("Entrada inválida! Por favor, digite um número real.")

    # Exibição dos resultados finais
    if total_digitados > 0:
        print("\n" + "="*30)
        print("      RESULTADO FINAL")
        print("="*30)
        print(f"Total de números:  {total_digitados}")
        print(f"Números positivos: {positivos}")
        print(f"Números negativos: {negativos}")
        print(f"Soma total:        {soma_total}")
        print("="*30)
    else:
        print("\nNenhum número (além do zero) foi digitado.")

# Executa o programa
estatisticas_numeros()
