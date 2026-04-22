from flask import Flask, render_template, request
from database import conectar


#Crear la app del proyecto

app = Flask(__name__)

#Crear la ruta principal 

@app.route('/')
def inicio():
    return render_template('index.html')
#crear ruta para registrar usuarios




    
if __name__ == '__main__':
     app.run(debug=True)
 