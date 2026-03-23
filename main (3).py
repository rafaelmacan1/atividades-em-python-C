def controle_notas():
    try:
        total_alunos = int(input("Quantos alunos existem na turma? "))
        if total_alunos <= 0:
            print("Quantidade inválida.")
            return
    except ValueError:
        print("Erro: Digite um número inteiro.")
        return

    # Contadores e acumuladores
    soma_notas = 0
    aprovados = 0
    recuperacao = 0
    reprovados = 0

    for i in range(1, total_alunos + 1):
        while True:
            try:
                nota = float(input(f"Digite a nota do aluno {i}: "))
                if 0 <= nota <= 10:
                    break
                else:
                    print("A nota deve estar entre 0 e 10.")
            except ValueError:
                print("Entrada inválida. Digite um número.")

        soma_notas += nota

        # Lógica de classificação
        if nota >= 7:
            aprovados += 1
        elif 5 <= nota < 7:
            recuperacao += 1
        else:
            reprovados += 1

    # Cálculos finais
    media_turma = soma_notas / total_alunos

    # Exibição dos resultados
    print("\n" + "="*30)
    print("      RESUMO DA TURMA")
    print("="*30)
    print(f"Média Geral:       {media_turma:.2f}")
    print(f"Aprovados:         {aprovados}")
    print(f"Em Recuperação:    {recuperacao}")
    print(f"Reprovados:        {reprovados}")
    print("="*30)

# Executa o programa
controle_notas()
