from flask import Flask, render_template, request,send_from_directory, redirect, url_for, flash
app = Flask(__name__)


# User folder
@app.route('/')
def index():
    return render_template("user/index.html")
@app.route('/crear_cuenta')
def crear_cuenta():
    return render_template("user/crear_cuenta.html")

@app.route('/iniciar_sesion', methods = ['POST'])
def iniciar_sesion():
    if request.method == 'POST':
        email = request.form['email']
    return render_template("user/iniciar_sesion.html")

@app.route('/menu')
def menu():
    return render_template("user/menu.html")


if __name__ == "__main__":
    app.run(debug=True)