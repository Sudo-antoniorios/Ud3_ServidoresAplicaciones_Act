from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def proyectos():
    return jsonify([
        {
            "titulo": "Portfolio DevOps",
            "descripcion": "Despliegue con Docker y Nginx",
            "tecnologias": ["Node.js", "Python", "PHP", "Docker"],
            "github": "https://github.com/antoniorios"
        }
    ])
