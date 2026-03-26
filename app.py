from flask import Flask, render_template, request
from database import conectar


#Crear la app del proyecto

app = Flask(__name__)

#Crear la ruta principal 

@app.route('/')
def inicio():
    return render_template('index.html')
#crear ruta para registrar usuarios

@app.route('/registrar', methods=['POST'])
def registrar():

    usuario = request.form['txtusu']
    password = request.form['txtcontraseña']
    rolusuario = request.form['xtrol']
    documento = request.form['txtdocumento']
    #llamar la conexion
    conn = conectar()
    cursor = conn.cursor()


    #crear sql
    sql = "INSERT INTO ususarios (usuario, password, rol, doc_emple )values(%s,%s,%s,%s)"
    cursor.execute(sql,(usuario, password, rolusuario, documento))
    conn.commit()

    return "usuario registrado"


    
if __name__ == '__main__':
     app.run(debug=True)
 