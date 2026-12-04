from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')

@app.route('/resultado1', methods=['POST'])
def resultado1():
    nombre = request.form['nombre']
    edad = int(request.form['edad'])
    tarros = int(request.form['tarros'])
    valor_tarro = 9000
    total_sin_descuento = tarros * valor_tarro
    if edad >= 18 and edad <= 30:
        descuento = total_sin_descuento * 0.15
    elif edad > 30:
        descuento = total_sin_descuento * 0.25
    else:
        descuento = 0
    total_a_pagar = total_sin_descuento - descuento

    return render_template('resultado1.html',
                           nombre=nombre,
                           total_sin_descuento=total_sin_descuento,
                           descuento=descuento,
                           total_a_pagar=total_a_pagar)

@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html')

@app.route('/resultado2', methods=['POST'])
def resultado2():
    nombre = request.form['nombre']
    password = request.form['password']

    usuarios = {
        'juan': 'admin',
        'pepe': 'user'
    }

    if nombre in usuarios and usuarios[nombre] == password:
        if nombre == 'juan':
            mensaje = 'Bienvenido Administrador Juan'
        else:
            mensaje = 'Bienvenido Usuario Pepe'
    else:
        mensaje = 'Usuario o contraseña incorrectos'

    return render_template('resultado2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)