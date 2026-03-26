from flask import Flask , render_template,url_for,flash,redirect,session,request
from database import conectar

#crear la app del proyecto
apps = Flask(__name__)
apps.secret_key= "789456123"

#crear la ruta de ingresar
@apps.route('/')
def login():
    return render_template("login.html")

#procesar el formulario
@apps.route('/login', methods=['POST'])
def login_form():
    #crear la variable -
    user= request.form['txtusu']
    password = request.form['txtcontra']
    
    #llamar a la bd
    conn = conectar()
    cursor = conn.cursor()
    
    sql = "SELECT * FROM ususarios WHERE usuario = %s AND password = %s"
    cursor.execute(sql,(user,password))
    
    #resultado de la consulta
    user = cursor.fetchone()
    
    if user:
        session['usuario'] = user[1]
        session['rol'] = user [3]

        rol = user[3] #Columna rol 
        
        if rol == rol:
            if rol == "administrador":
                return render_template("index.html")
            else:
                return "Bienvenido empleado"
        else:
            return "Rol incorrecto"
    else:
        flash("Usuario o contraseña incorrecto", "danger")
        return redirect(url_for('login_form'))
    
    

#Validar sesion en la pagina inicial    
@apps.route('/inicio')
def inicio():
    if  'usuario' not in session:
        return redirect(url_for('login'))
    else:
        render_template('index.html')
        
#Cerrar sesión
@apps.route('/salir')
def salir():
    session.clear()
    return redirect(url_for('login'))
    
if __name__ == '__main__':
    apps.run(debug=True)