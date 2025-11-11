import mysql.connector # Importa el conector de MySQL
from mysql.connector import errorcode # Importa códigos de error específicos

# --- CONFIGURACIÓN DE LA BASE DE DATOS ---
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '100596', 
    'database': 'productos_db'
}

def get_db_connection():
    """
    Establece una conexión a la base de datos y la retorna.
    Esta capa SÓLO maneja la conectividad y no ejecuta SQL.
    """
    try:
        # Intenta conectar usando el diccionario de configuración
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("ERROR DB: Usuario o contraseña incorrectos.")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("ERROR DB: La base de datos no existe.")
        else:
            print(f"ERROR DB: {err}")
        return None