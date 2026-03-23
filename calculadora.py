def calculadora_estatistica():
    # Pergunta a quantidade de números
    try:
        quantidade = int(input("Quantos números você deseja digitar? "))
        
        if quantidade <= 0:
            print("Por favor, digite um número maior que zero.")
            return
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")
        return

    numeros = []

    # Loop para coletar os números
    for i in range(quantidade):
        while True:
            try:
                num = float(input(f"Digite o {i+1}º número: "))
                numeros.append(num)
                break
            except ValueError:
                print("Valor inválido! Digite um número real.")

    # Processamento dos dados
    soma_total = sum(numeros)
    media = soma_total / quantidade
    maior_numero = max(numeros)
    menor_numero = min(numeros)

    # Exibição dos resultados
    print("\n--- Resultados ---")
    print(f"Soma total: {soma_total}")
    print(f"Média: {media:.2f}")
    print(f"Maior número: {maior_numero}")
    print(f"Menor número: {menor_numero}")

# Executa o programa
calculadora_estatistica()
