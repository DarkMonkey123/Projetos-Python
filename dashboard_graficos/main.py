import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("producao.csv")
producao_produto = df.groupby("produto")["quantidade"].sum()
quantidade_dia = df.groupby("data")["quantidade"].sum()
total_refugo = df.groupby("turno")["refugo"].sum()

fig, ax = plt.subplots()

ax.bar(producao_produto.index, producao_produto.values)
ax.set_title("Produção por Produto")
ax.set_xlabel("Produto")
ax.set_ylabel("Quantidade")

fig.savefig("grafico_barras.png")

fig, ax = plt.subplots()

ax.plot(quantidade_dia.index, quantidade_dia.values)
ax.set_title("Quantidade Produzida por dia")
ax.set_xlabel("Dia")
ax.set_ylabel("Quantidade")

fig.savefig("grafico_linhas.png")

fig, ax = plt.subplots()

ax.pie(total_refugo.values, labels=total_refugo.index, autopct="%1.1f%%", startangle=90)

fig.savefig("grafico_pizza.png")
