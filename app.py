from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

DATA_FILE = "pacientes.json"


# ---------- funciones helpers ----------
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# ---------- rutas ----------
@app.route("/")
def index():
    pacientes = load_data()
    return render_template("index.html", pacientes=pacientes)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        pacientes = load_data()

        nuevo = {
            "id": len(pacientes) + 1,
            "nombre": request.form["nombre"],
            "edad": request.form["edad"],
            "diagnostico": request.form["diagnostico"]
        }

        pacientes.append(nuevo)
        save_data(pacientes)

        return redirect("/")

    return render_template("add.html")


@app.route("/delete/<int:id>")
def delete(id):
    pacientes = load_data()
    pacientes = [p for p in pacientes if p["id"] != id]
    save_data(pacientes)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
