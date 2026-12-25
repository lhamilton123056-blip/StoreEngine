import pymysql
import os
from dotenv import load_dotenv

load_dotenv()
db = "cuentan"

def inicializar_bd():
    db = conexion("cuentan",7,8)
    db.conn.close()
    
def conectpymy():
    return pymysql.connect(
        host = 'localhost',
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        database = "cuentan"
    )

class conexion:
    conn=None
    cursor=None
    db=None
    fetch=None
    n_cols=None
    n_tab=None

    instrucciones=["use","insert","select","update","delete"]
    
    def __init__(self, database, num_columns, num_tablas):
        self.ConexionSQL()
        self.n_tab = num_tablas
        self.db = database
        self.n_cols = num_columns
        self.cursor = self.conn.cursor()
        self.conectarDB("")
        
    def ConexionSQL(self):
        try:
            # print("conexion 1")
            self.conn = pymysql.connect(host = 'localhost', 
                        user = os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD"))
        except:
            # print("conexion 2")
            self.conn = pymysql.connect(host = 'localhost', user = 'root', password="")
            
    def conectarDB(self, extension):
        nombre_db = self.db + extension
        query =(
            "SELECT schema_name "
            "FROM information_schema.schemata "
            f"WHERE schema_name = '{nombre_db}'"
        )
        self.execute_query(query)
        existe_db = len(self.getFetch()) > 0

        if not existe_db:
            self.execute_query(
                f"CREATE DATABASE IF NOT EXISTS {nombre_db}"
            )

            self.execute_query(f"USE {nombre_db}")
            self.crear_tablas()

            print("Base de datos creada correctamente")
            return

        self.execute_query(f"USE {nombre_db}")

        query = (
            "SELECT table_name FROM information_schema.tables "
            f"WHERE table_schema = '{nombre_db}'"
        )

        self.execute_query(query)

        tablas_existentes = {
            fila[0] for fila in self.getFetch()
        }

        tablas_esperadas = {
            "cuentas",
            "empleados",
            "categoria",
            "plataformas",
            "productos",
            "videojuego_has_plataforma",
            "imagenes_productos",
            "historial"
        }
        if tablas_existentes == tablas_esperadas:
            print("La BD es correcta")

        else:
            print("Las tablas no coinciden")
        
            print("Tablas existentes:", tablas_existentes)
            print("Tablas esperadas:", tablas_esperadas)

            print("Faltantes:", tablas_esperadas - tablas_existentes)
            print("Adicionales:", tablas_existentes - tablas_esperadas) 
            
    def getFetch(self):
        return self.fetch
        
    def crear_DB(self, extension):
        self.execute_query(f"create schema {self.db+extension}")
        self.execute_query(f"use {self.db+extension}")
        self.crear_tablas()      
        
    def execute_query(self, query):
        try:
            print(query)

            self.cursor.execute(query)

            print("___Consulta exitosa")

            # Si la consulta devuelve resultados
            if self.cursor.description is not None:
                self.fetch = self.cursor.fetchall()
                return self.fetch

            # Si no devuelve resultados
            self.conn.commit()
            return 1

        except Exception as e:
            print("_________________> Fallo la consulta")
            print(e)
            return -1
        
    def crear_tablas(self):
        instrucciones_creacion = ("CREATE TABLE", "INSERT INTO")
        
        queries = (
               (
                " cuentas (id_cuenta int auto_increment PRIMARY KEY, "
                    "nombre varchar(50) not null,telefono varchar(10) not null, "
                    "edad int(3) not null,email varchar(100) not null, "
                    "psw varchar(20) not null,foto_perfil varchar(200));",
                    
                " empleados(id_empleado int not null auto_increment primary key, "
                    "id_cuenta int not null,rango int not null, "
                    "foreign key (id_cuenta) references cuentas(id_cuenta));",
                    
                " categoria(id_categoria int not null primary key auto_increment, "
                    "nombre varchar(20) not null);",
                    
                " plataformas(id_plataforma int not null auto_increment primary key, "
                    "nombre varchar(20));",
                
                " productos(codigo int not null auto_increment primary key, "
                    "nombre varchar(50),categoria int not null,n_ventas int not null, "
                    "precio float not null,descuento float(9),fecha_limite_descuento date, "
                    "existencias varchar(4),descripcion varchar(150), "
                    "img_presentacion varchar(200),"
                    "foreign key (categoria) references categoria(id_categoria));",
                    
                " videojuego_has_plataforma(cod_videojuego int not null, "
                    "plataforma int not null, "
                    "foreign key(cod_videojuego) references productos(codigo), "
                    "foreign key (plataforma) references plataformas(id_plataforma));",
                
                " imagenes_productos(id_imagen int primary key not null auto_increment,"
                    "direccion varchar(200),codigo_producto int not null,"
                    "foreign key (codigo_producto) references productos(codigo));",
                
                " historial(id_registro int auto_increment primary key, "
                    "id_cuenta int not null, codigo_producto int not null, "
                    "cantidad int not null,total float not null, "
                    "concretado boolean not null, fecha date not null, "
                    "foreign key(id_cuenta) references cuentas(id_cuenta), "
                    "foreign key(codigo_producto) references productos(codigo));" 
            )         
        )
        
        for c in range(0,2):
            for query in queries[c]:
                self.execute_query(instrucciones_creacion[c] + " " + query)
        
        self.execute_query("set sql_safe_updates=0")
        
    def detectar_Instruccion(self, query):
        query = query.lower()
        SinEspacios = query.replace(" ","")
        c = 0
        for inst in self.instrucciones:
            if((SinEspacios.split(inst))[0]==""):
                return c
            c+=1