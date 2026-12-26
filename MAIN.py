from flask import Flask, render_template, request,send_from_directory, redirect, url_for, flash, session
from werkzeug.security import check_password_hash
import os

from conexion import conectpymy, inicializar_bd
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

inicializar_bd()

# User folder
@app.route('/')
def index():
    return render_template("user/index.html")
@app.route('/crear_cuenta')
def crear_cuenta():
    return render_template("user/crear_cuenta.html")

@app.route('/iniciar_sesion', methods = ['GET','POST'])
def iniciar_sesion():
    if request.method == 'POST':
        email = request.form['email']
        psw = request.form['contraseña']

        conn = conectpymy()
        cursor = conn.cursor()
        
        try:
            query = """ 
                SELECT id_cuenta, nombre, telefono, email, psw 
                FROM cuentas 
                WHERE email = %s
            """
            
            cursor.execute(query, (email,))
            usuario = cursor.fetchone()
            
            if usuario and usuario[4] == psw:
                session['id_cuenta'] = usuario[0]
                session['nombre'] = usuario[1]
                print("Inicio de sesion correctos, se dirigirá a menu")
                return redirect(url_for('menu'))
            
            return render_template("user/iniciar_sesion.html", 
                                   error = "correo o contraseña incorrectos")
            
        except Exception as e:
            print("Error al iniciar sesion: ", e)
            
            return render_template("user/iniciar_sesion.html",
                                   error = "Ocurrio un error al iniciar sesion")
            
        finally:
            cursor.close()
            conn.close()
    return render_template("user/iniciar_sesion.html")

@app.route('/menu')
def menu():
    return render_template("user/menu.html")


@app.route('/iniciar_sesion.css')
def serve_iniciar_sesion_css():
    return send_from_directory('static', 'iniciar_sesion.css')

if __name__ == "__main__":
    app.run(debug=True)