from flask import Flask, render_template, request,send_from_directory, redirect, url_for, flash, session
from werkzeug.security import check_password_hash, generate_password_hash
import os

from conexion import conectpymy, inicializar_bd
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

inicializar_bd()

# User folder
@app.route('/')
def index():
    return render_template("user/index.html")


@app.route('/crear_cuenta', methods=['POST', 'GET'])
def crear_cuenta():
    mnsj = ""
    
    if request.method == 'POST':
        conn = None
        try:
            nombre = request.form['nombre']
            telefono = request.form['telefono']
            edad = int(request.form['edad'])
            email = request.form['email']
            psw = request.form['psw']
            
            conn = conectpymy()
            cursor = conn.cursor()
        
            cursor.execute(
                "SELECT id_cuenta FROM cuentas WHERE email =%s",
                (email,)
            )
            
            if cursor.fetchone() is None: # no hay emails iguales
                cursor.execute(
                    "INSERT INTO cuentas(nombre, telefono, edad, email, psw)"
                    " VALUES (%s, %s, %s, %s, %s)",
                    (nombre, telefono, edad, email, generate_password_hash(psw))
                )
                conn.commit()
                return redirect(url_for('menu', id = cursor.lastrowid, nombre = nombre))
            mnsj = "ERROR: el correo ya exsiste"
            
        except Exception as e:
            print("ERROR al crear la cuenta: ", e)
            mnsj = "Ocurrió un error al crear la cuenta"
        
        finally:
            conn.close()
            cursor.close()
    return render_template("user/crear_cuenta.html", datos = request.form, mnsj = mnsj)



@app.route('/iniciar_sesion', methods = ['GET','POST'])
def iniciar_sesion():
    if request.method == 'POST':
        email = request.form['email']
        psw = request.form['psw']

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
                return redirect(url_for('menu', id =usuario[0], nombre = usuario[1]))
            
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
@app.route('/menu/<int:id>/<string:nombre>')
def menu(id=None, nombre=None):
    if nombre:
        mensaje = f"Bienvenido {nombre}"
    else:
        mensaje = "Bienvenido"

    return render_template("user/menu.html", id_user=id, mensaje=mensaje)




@app.route('/articles')
def articles():
    return render_template("Shop/articles.html")

@app.route('/ajustes')
def ajustes():
    return render_template("user/ajustes.html")



#LAYOUTS
@app.route('/layout_menu')
def layout_menu():
    return render_template("layout/layout_menu.html")

@app.route('/articles_menu')
def articles_menu():
    return render_template("layout/articles_menu.html")

if __name__ == "__main__":
    app.run(debug=True)