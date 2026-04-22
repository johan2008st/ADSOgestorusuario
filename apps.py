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
                return  redirect(url_for('inicio'))
    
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
    
    conn = conectar()
    cursor = conn.cursor()

    sql = "SELECT * FROM ususarios"
    cursor.execute(sql)

    lista = cursor.fetchall()

    #obtener los empleados
    sql = "SELECT * FROM empleados"
    cursor.execute(sql)
    empleados = cursor.fetchall()

    
    return render_template('index.html', ususarios=session['usuario'], usuarios=lista, empleados=empleados)


#Cerrar sesión
@apps.route('/salir')
def salir():
    session.clear()
    return redirect(url_for('login'))

#crear una ruta para eliminar los usuarios tipo empleado
@apps.route('/eliminar/<int:id>')
def eliminar(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    con = conectar()
    cursor = con.cursor()
    
# buscar el usuario
    sql = "SELECT rol FROM ususarios WHERE id_ususario = %s"
    cursor.execute(sql,(id,))

    usuario = cursor.fetchone()

    #validar el usuario
    if usuario:
        rol = usuario[0]

        if rol == "administrador":
            flash("no se puede eliminar el administrador")

        else:
              cursor.execute("DELETE FROM ususarios WHERE id_ususario = %s",(id,))
              con.commit()
              flash("Usuario eliminado correctamente")

    cursor.close()
    con.close()
    return redirect(url_for('inicio'))

@apps.route('/registrar', methods=['POST'])
def registrar():

    usuario = request.form['txtusu']
    password = request.form['txtcontraseña']
    rolusuario = request.form['xtrol']
    documento = request.form['txtdocumento']
    #llamar la conexion
    conn = conectar()
    cursor = conn.cursor()


    #crear sql
    sql = "INSERT INTO ususarios (usuario, password, rol, documento )values(%s,%s,%s,%s)"
    cursor.execute(sql,(usuario, password, rolusuario, documento))
    conn.commit()

    return redirect(url_for('inicio'))

    

@apps.route('/registraremple', methods=['POST'])
def registraremple():
    nombre = request.form['txtnombre']
    apellido = request.form['txtapellido']
    departamento = request.form['txtdepartamento']
    doc_emple = request.form['txtdocumento']
    cargo = request.form['txtcargo']
    horas_extra = int(request.form['txtextra'])
    bonificacion = float(request.form['txtbonificacion'])

    def SalarioBase():
        if cargo == "gerente":
            return 5000000
        elif cargo == "administrador":
            return 3500000
        elif cargo == "contador":
            return 2800000
        else:
            return 1800000
    
    salarioBase = SalarioBase()
    valorextra = horas_extra * 3000
    salario = salarioBase + valorextra + bonificacion
    salud = salario* 0.04
    pension = salario * 0.04
    salarioneto = salario - salud - pension
        
    con = conectar()
    cursor = con.cursor()
    sqldepa = "SELECT id_area FROM departamento WHERE nombre_area = %s"
    cursor.execute(sqldepa, (departamento,))
    resultado = cursor.fetchone()
    if resultado:
        departamento = resultado[0]
    
        sql = "INSERT INTO empleados (nombre_emple,apellido_emple,doc_emple, cargo, salario_base, horas_extra, bonificacion, salud, pension, salario_neto, idDep) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
        
        datos = (nombre, apellido, doc_emple, cargo, salario, horas_extra, bonificacion, salud, pension, salarioneto, departamento)
        cursor.execute(sql, datos)
        con.commit()
        print("Empleado guardado en la base de datos")
    else:
        print("El departamento no existe, por favor registre el departamento antes de registrar el empleado")
    return redirect(url_for("inicio"))

#ruta para eliminar empleados
@apps.route('/eliminar_emple/<int:id>')
def eliminar_emple(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    con = conectar()
    cursor = con.cursor()
    
    cursor.execute("DELETE FROM empleados WHERE id_emple = %s",(id,))
    con.commit()
    flash("Empleado eliminado correctamente")

    cursor.close()
    con.close()
    return redirect(url_for('inicio'))


@apps.route('/editarusuario/<int:id>')
def editarusuario(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    con = conectar()
    cursor = con.cursor()
    
    sql = "SELECT * FROM ususarios WHERE id_ususario = %s"
    cursor.execute(sql,(id,))

    usuario = cursor.fetchone()

    cursor.close()
    con.close()

    return render_template('editar_usuario.html', usuario=usuario)


@apps.route('/actualizarusuario/<int:id>', methods=['POST'])
def actualizar_usuario(id):

    id = request.form['id']
    usuario = request.form['txtusu']
    password = request.form['txtcontraseña']
    rol = request.form['xtrol']

    con = conectar()
    cursor = con.cursor()

    sql = "UPDATE ususarios SET usuario = %s, password = %s, rol = %s WHERE id_ususario = %s"
    
    cursor.execute(sql,(usuario, password, rol, id))
    con.commit()

    cursor.close()
    con.close()
    return redirect(url_for('inicio'))


@apps.route('/editar_empleado/<int:id>')
def editar_empleado(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    con = conectar()
    cursor = con.cursor()
    
    sql = "SELECT * FROM empleados WHERE id_emple = %s"
    cursor.execute(sql,(id,))
    empleado = cursor.fetchone()

    cursor.close()
    con.close()

    return render_template('editar_empleado.html', empleado=empleado)


@apps.route('/actualizarempleado/<int:id>', methods=['POST'])
def actualizar_empleado(id):

    id = request.form['id']
    nombre = request.form['txtnombre']
    apellido = request.form['txtapellido']
    departamento = request.form['txtdepartamento']
    cargo = request.form['txtcargo']
    horas_extra = int(request.form['txtextra'])
    bonificacion = float(request.form['txtbonificacion'])

    def SalarioBase():
        if cargo == "gerente":
            return 5000000
        elif cargo == "administrador":
            return 3500000
        elif cargo == "contador":
            return 2800000
        else:
            return 1800000
    
    salarioBase = SalarioBase()
    valorextra = horas_extra * 3000
    salario = salarioBase + valorextra + bonificacion
    salud = salario* 0.04
    pension = salario * 0.04
    salarioneto = salario - salud - pension
    
    con = conectar()
    cursor = con.cursor()
    sqldepa = "SELECT id_area FROM departamento WHERE nombre_area = %s"
    cursor.execute(sqldepa, (departamento,))
    resultado = cursor.fetchone()
    if resultado:
        departamento = resultado[0]
    sql = "UPDATE empleados SET nombre_emple = %s, apellido_emple = %s, cargo = %s, salario_base = %s, horas_extra = %s, bonificacion = %s, idDep = %s, salud = %s, pension = %s, salario_neto = %s WHERE id_emple = %s"
    datos = (nombre, apellido, cargo, salarioBase, horas_extra, bonificacion, departamento, salud, pension, salarioneto, id)
    cursor.execute(sql, datos)
    con.commit()
    cursor.close()
    con.close()
    return redirect(url_for('inicio'))



    
if __name__ == '__main__':
    apps.run(debug=True)