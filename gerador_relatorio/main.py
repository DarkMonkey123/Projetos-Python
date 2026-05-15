import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime


df = pd.read_csv("producao.csv")
print(df)

total = df["quantidade"].sum()
total_refugo = df["refugo"].sum()
media_por_turno = df.groupby("turno")["quantidade"].mean()
producao_produto = df.groupby("produto")["quantidade"].sum()

print(f"Total produzido: {total}")
print(f"Total de refugo: {total_refugo}")
print(f"Média de quantidade por turno: {media_por_turno}")
print(f"Produção por produto: {producao_produto}")

resumo = producao_produto.reset_index()

with pd.ExcelWriter("relatorio.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Dados", index=False)
    resumo.to_excel(writer, sheet_name="Resumo", index=False)

c = canvas.Canvas("relatorio.pdf", pagesize=A4)
largura, altura = A4

c.drawString(100, 750, "Relatório de Produção")
data_hoje = datetime.now().strftime("%d/%m/%Y")
c.drawString(100, 730, f"Data: {data_hoje}")

c.drawString(100, 700, f"Total Produzido: {total}")
c.drawString(100, 680, f"Total de refugo: {total_refugo}")

y = 640

for _, linha in resumo.iterrows():
    c.drawString(100, y, f"{linha["produto"]}: {linha["quantidade"]}")
    y -= 20
c.save()