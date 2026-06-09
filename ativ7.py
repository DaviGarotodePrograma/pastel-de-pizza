vitorias = 0
empates = 0
derrotas = 0
pontuacao = 0

n_jogos = int(input("Digite a quantidade de jogos: "))

for i in range(n_jogos):
    gols_galo = int(input(f"Gols do Galo no jogo {i+1}: "))
    gols_oponente = int(input(f"Gols do oponente no jogo {i+1}: "))
    
    if gols_galo > gols_oponente:
        vitorias += 1
        pontuacao += 3
    elif gols_galo == gols_oponente:
        empates += 1
        pontuacao += 1
    else:
        derrotas += 1
        # Derrota soma 0 pontos, não precisa de cálculo

print("\n--- Resultado Final ---")
print(f"Vitórias: {vitorias}")
print(f"Empates: {empates}")
print(f"Derrotas: {derrotas}")
print(f"Pontuação: {pontuacao}")