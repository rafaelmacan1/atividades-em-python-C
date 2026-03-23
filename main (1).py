def sistema_votacao():
    print("--- Simulador de Eleição ---")
    print("Candidatos: [1] Alice | [2] Bob | [3] Carol")
    
    # 1. Definir os contadores de votos
    votos_cand1 = 0
    votos_cand2 = 0
    votos_cand3 = 0

    # 2. Perguntar a quantidade de eleitores
    try:
        total_eleitores = int(input("\nQuantas pessoas vão votar hoje? "))
        if total_eleitores <= 0:
            print("Nenhum voto a ser computado.")
            return
    except ValueError:
        print("Erro: Digite um número inteiro de eleitores.")
        return

    # 3. Loop de votação
    for i in range(total_eleitores):
        while True:
            voto = input(f"Eleitor {i+1}, digite seu voto (1, 2 ou 3): ")
            
            if voto == '1':
                votos_cand1 += 1
                break
            elif voto == '2':
                votos_cand2 += 1
                break
            elif voto == '3':
                votos_cand3 += 1
                break
            else:
                print("Voto inválido! Escolha apenas entre 1, 2 ou 3.")

    # 4. Exibir resultados individuais
    print("\n" + "="*20)
    print("RESULTADO FINAL:")
    print(f"Alice: {votos_cand1} votos")
    print(f"Bob:   {votos_cand2} votos")
    print(f"Carol: {votos_cand3} votos")
    print("="*20)

    # 5. Determinar o vencedor
    # Criamos um dicionário para facilitar a comparação
    resultados = {
        "Alice": votos_cand1,
        "Bob": votos_cand2,
        "Carol": votos_cand3
    }
    
    vencedor = max(resultados, key=resultados.get)
    max_votos = resultados[vencedor]

    # Verificar se houve empate técnico no topo
    empate = [nome for nome, qtd in resultados.items() if qtd == max_votos]

    if len(empate) > 1:
        print(f"Empate entre: {', '.join(empate)}!")
    else:
        print(f"VENCEDOR(A): {vencedor}!")

# Iniciar o programa
sistema_votacao()
