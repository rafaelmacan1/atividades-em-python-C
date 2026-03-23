def gerador_de_tabuada():
    while True:
        try:
            # Pede o número para a tabuada
            numero = int(input("\nDigite o número que deseja ver a tabuada: "))
            
            print(f"\n--- Tabuada do {numero} ---")
            for i in range(1, 11):
                resultado = numero * i
                print(f"{numero} x {i} = {resultado}")
            print("------------------------\n")
            
            # Pergunta se deseja continuar
            continuar = input("Deseja ver a tabuada de outro número? (1 para Sim / 0 para Não): ")
            
            if continuar == '0':
                print("Encerrando o programa... Até logo!")
                break
            elif continuar != '1':
                print("Opção inválida, mas vou assumir que deseja sair.")
                break
                
        except ValueError:
            print("Por favor, digite apenas números inteiros.")

# Executa o programa
gerador_de_tabuada()
