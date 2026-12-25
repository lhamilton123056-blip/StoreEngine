from flask import Flask, render_template, request,send_from_directory, redirect, url_for, flash
from werkzeug.security import check_password_hash


from conexion import conectpymy, inicializar_bd
app = Flask(__name__)

inicializar_bd()

# User folder
@app.route('/')
def index():
    return render_template("user/index.html")
@app.route('/crear_cuenta')
def crear_cuenta():
    return render_template("user/crear_cuenta.html")

@app.route('/iniciar_sesion')
def iniciar_sesion():
    return render_template("user/iniciar_sesion.html")

@app.route('/menu')
def menu():
    return render_template("user/menu.html")


if __name__ == "__main__":
    app.run(debug=True)