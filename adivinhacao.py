import random

def jogar_adivinhacao():
    # O computador escolhe um número secreto entre 1 e 100
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    acertou = False

    print("=== JOGO DA ADIVINHAÇÃO ===")
    print("Estou pensando em um número entre 1 e 100...")

    while not acertou:
        try:
            chute = int(input("Qual é o seu palpite? "))
            tentativas += 1 # Incrementa o contador a cada tentativa

            if chute == numero_secreto:
                print(f"\n✨ PARABÉNS! Você acertou o número {numero_secreto}!")
                print(f"Você precisou de {tentativas} tentativas.")
                acertou = True
            elif chute > numero_secreto:
                print("Muito ALTO! Tente um número menor.")
            else:
                print("Muito BAIXO! Tente um número maior.")
        
        except ValueError:
            print("Por favor, digite um número inteiro válido.")

# Inicia o jogo
jogar_adivinhacao()
