import mysql.connector

def conectar():
    #conectar con la base de datos

    conn = mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        password = "",
        database = "empresaa"
    )
    
    if conn.is_connected():
        print("Conectado a la base de datos")
        return conn
conectar()