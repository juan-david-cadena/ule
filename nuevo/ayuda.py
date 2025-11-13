from flask import Flask, render_template, request
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("formularios.html")

@app.route("/registro")
def registro():
    return render_template("index.html")

@app.route("/iniciar sesion")
def iniciar():
    return render_template('inicio_sesion.html')

if __name__ == '__main__':
    app.run(debug=True)


def conectar():
    try:
        conexion = psycopg2.connect(
            host="localhost",
            database="ejemplo sena",
            user="postgres",
            password="123456"
        )
        print("Conexión exitosa a la base de datos")
        return conexion
    except Exception as e:
        print(f"Error al conectar a la base de datos:")

if __name__ == "__main__":
    conectar()

@app.route('/guardar', methods=['POST'])
def guardar():
    nombre = request.form['nombre']
    apellido = request.form['apellido']
    edad = request.form['edad']
    documento = request.form['numero de documento']
    telefono = request.form['telefono']

    conn = conectar()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO usuarios (nombre, apellido, edad, documento, telefono) VALUES (%s, %s, %s, %s, %s)",
        (nombre, apellido, edad, documento, telefono)
    )

    conn.commit()
    cur.close()
    conn.close()

    return f"<h3>Usuario {nombre} registrado con éxito!</h3>"