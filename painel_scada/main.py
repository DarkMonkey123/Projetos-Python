from flask import Flask, render_template
import pandas as pd

df = pd.read_csv("producao.csv")
total_produzido = df["quantidade"].sum()
dados = df.to_dict("records")

app = Flask(__name__)

@app.route("/")
def nome_da_funcao():
    return render_template("index.html", total = total_produzido, dados = dados)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
