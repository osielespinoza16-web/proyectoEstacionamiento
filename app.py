from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/alumno")
def alumno():
    return render_template("alumno.html")

@app.route("/profesor")
def profesor():
    return render_template("profesor.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)