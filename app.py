from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    profil = {
        "nom": "Camara Nouha",
        "titre": "Ingénieur en Intelligence Artificielle",
    }
    return render_template("index.html", profil=profil)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
