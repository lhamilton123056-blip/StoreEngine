import pymysql
import os
from dotenv import load_dotenv

load_dotenv()
db = "cuentan"

def inicializar_db():
    db.conexion("cuentan",7,8)
    db.conn.close()
    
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