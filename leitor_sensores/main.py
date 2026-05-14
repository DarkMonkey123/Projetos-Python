import csv

with open("sensores.csv", newline="") as arquivo:
    leitor = csv.DictReader(arquivo)
    temperaturas = []
    pressoes = []
    niveis = []

    print("=" * 30 + " Alarmes Detectados " + "=" * 30)

    for linha in leitor:
        temperaturas.append(float(linha["temperatura"]))
        pressoes.append(float(linha["pressao"]))
        niveis.append(float(linha["nivel"]))
        if float(linha["temperatura"]) >= 250:
            print(f"[{linha['timestamp']}] Temperatura acima do limite: {float(linha['temperatura']):.2f}")
        if float(linha["pressao"]) >= 10:
            print(f"[{linha['timestamp']}] Pressão acima do limite: {float(linha['pressao']):.2f}")
        if float(linha["nivel"]) >= 80:
            print(f"[{linha['timestamp']}] Nível acima do limite: {float(linha['nivel']):.2f}")

    print("=" * 30 + " Relatório de Sensores " + "=" * 30)
    minimo_t = min(temperaturas)
    maximo_t = max(temperaturas)
    media_t = sum(temperaturas) / len(temperaturas)

    minimo_p = min(pressoes)
    maximo_p = max(pressoes)
    media_p = sum(pressoes) / len(pressoes)

    minimo_n = min(niveis)
    maximo_n = max(niveis)
    media_n = sum(niveis) / len(niveis)

    print(f"Temperatura: min={minimo_t:.2f} | max={maximo_t:.2f} | média={media_t:.2f}")
    print(f"Pressão: min={minimo_p:.2f} | max={maximo_p:.2f} | média={media_p:.2f}")
    print(f"Nível: min={minimo_n:.2f} | max={maximo_n:.2f} | média={media_n:.2f}")