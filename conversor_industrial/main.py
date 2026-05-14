conversao = {
    "C_para_F": lambda c: (c * 9/5) + 32,
    "F_para_C": lambda f: (f - 32) * 5/9,
    "C_para_K": lambda c: c + 273.15,
    "K_para_C": lambda k: k - 273.15,
    "F_para_K": lambda f: (f - 32) * 5/9 + 273.15,
    "K_para_F": lambda k: (k - 273.15) * 9/5 + 32,

    "BAR_para_PSI": lambda b: b * 14.5038,
    "PSI_para_BAR": lambda p: p / 14.5038,
    "BAR_para_KPA": lambda b: b * 100,
    "KPA_para_BAR": lambda k: k / 100,
    "PSI_para_KPA": lambda p: p * 6.89476,
    "KPA_para_PSI": lambda k: k / 6.89476,

    "M3H_para_LMIN": lambda v: v * 16.6667,
    "LMIN_para_M3H": lambda v: v / 16.6667
}
categorias = {
    1: ("Temperatura", "C, F, K"),
    2: ("Pressão", "BAR, PSI, KPA"),
    3: ("Vazão", "M3H, LMIN"),
}
while True:
    categ = int(
        input("Escolha a Categoria (1-Temperatura, 2-Pressão, 3-Nível): "))
    if categ in categorias:
        nome, opcoes = categorias[categ]
        orig = input(f"Digite a origem ({opcoes}): ")
        dest = input(f"Digite o destino ({opcoes}): ")
        valor = float(input("Digite o valor a ser convertido: "))
        chave = f"{orig.upper()}_para_{dest.upper()}"
        if chave in conversao:
            resultado = conversao[chave](valor)
            print(f"Resultado: {resultado:.2f}")
        else:
            print("Conversão Invalida!")

    elif categ not in categorias:
        print("Operação Inválida")

    op = input("Deseja continuar a operação? (S/N): ")

    if op.upper() == "N":
        break
