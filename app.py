from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import os

app = Flask(__name__)
DATA_FILE = "data.csv"

def init_data(colonnes):
    if not os.path.exists(DATA_FILE):
        df = pd.DataFrame(columns=colonnes)
        df.to_csv(DATA_FILE, index=False)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ajouter", methods=["POST"])
def ajouter():
    donnees = request.form.to_dict()
    colonnes = list(donnees.keys())
    init_data(colonnes)
    df = pd.read_csv(DATA_FILE)
    nouvelle_ligne = pd.DataFrame([donnees])
    df = pd.concat([df, nouvelle_ligne], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)
    return redirect(url_for("index"))

@app.route("/analyse")
def analyse():
    if not os.path.exists(DATA_FILE):
        return render_template("analyse.html", stats=None, colonnes=[])
    df = pd.read_csv(DATA_FILE)
    colonnes_num = df.select_dtypes(include="number").columns.tolist()
    stats = {}
    for col in colonnes_num:
        stats[col] = {
            "moyenne": round(df[col].mean(), 2),
            "mediane": round(df[col].median(), 2),
            "ecart_type": round(df[col].std(), 2),
            "min": round(df[col].min(), 2),
            "max": round(df[col].max(), 2),
            "count": int(df[col].count())
        }
    return render_template("analyse.html", stats=stats, colonnes=colonnes_num)

if __name__ == "__main__":
    app.run(debug=True)
