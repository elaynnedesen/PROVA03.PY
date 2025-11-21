# Jogo de Adivinhação
# Objetivo: Adivinhar o número correto em até 3 tentativas

numero_secreto = 7
tentativas = 0
numero_tentativas_max = 3

print("=" * 50)
print("Bem-vindo ao Jogo de Adivinhação!")
print("=" * 50)
print(f"Tente adivinhar um número entre 1 e 10")
print(f"Você tem {numero_tentativas_max} tentativas\n")

while tentativas < numero_tentativas_max:
    tentativas += 1
    
    # Solicita a entrada do jogador
    try:
        palpite = int(input(f"Tentativa {tentativas}/{numero_tentativas_max} - Digite seu palpite: "))
    except ValueError:
        print("❌ Por favor, digite um número válido!\n")
        tentativas -= 1
        continue
    
    # Verifica se o palpite está na faixa válida
    if palpite < 1 or palpite > 10:
        print("⚠️  Digite um número entre 1 e 10!\n")
        tentativas -= 1
        continue
    
    # Verifica se acertou
    if palpite == numero_secreto:
        print(f"\n🎉 Parabéns! Você acertou!")
        print(f"   O número correto era {numero_secreto}")
        print(f"   Você conseguiu em {tentativas} tentativa(s)!\n")
        break
    elif palpite < numero_secreto:
        print(f"   ❌ Errado! O número secreto é MAIOR que {palpite}\n")
    else:
        print(f"   ❌ Errado! O número secreto é MENOR que {palpite}\n")
else:
    # Este bloco else é executado quando o while termina naturalmente
    # (ou seja, quando não há break)
    print("😢 Game Over!")
    print(f"   Suas tentativas acabaram. O número secreto era {numero_secreto}")
    print("   Tente novamente!\n")

print("=" * 50)
print("Obrigado por jogar!")
print("=" * 50)
