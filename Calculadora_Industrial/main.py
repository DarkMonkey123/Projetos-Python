print()
print("=== Painel de Controle Industrial ===")
nome = input("Digite seu nome: ")
print(f"Bem-Vindo, {nome}!")

def verificar_sensor(nome_sensor, valor, limite):
    if (valor < limite):
        print(f"{nome_sensor}: normal! {valor}")
    else:
        print(f"Alerta: {nome_sensor} acima do limite! {valor}")
def ler_sensor(nome_sensor):
    while True:
        try:
            valor = float(input(f"Digite o valor - {nome_sensor}: "))
            return(valor)
        except ValueError:
            print("Erro! Digite apenas números.")

while True:
    temperatura = ler_sensor("Temperatura")
    pressao = ler_sensor("Pressão")
    nivel = ler_sensor("Nível")
    print("=" * 40)
    verificar_sensor("Temperatura", temperatura, 250)
    verificar_sensor("Pressão", pressao, 10)
    verificar_sensor("Nível", nivel, 80)
    print("=" * 40)
    opcao = input("\nDeseja fazer outra verificação? (S/N): ")
    if opcao.upper() == "N":
        print("Encerrando painel...")
        break
