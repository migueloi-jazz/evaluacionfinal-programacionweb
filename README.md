# Evaluación Final - Programación Web

Aplicación web con Flask que resuelve dos ejercicios mediante formularios.

## Estructura del proyecto

```
Proyecto-examen/
├── main.py                      # Aplicación Flask: rutas y lógica de los ejercicios
├── requirements.txt             # Dependencias del proyecto
├── templates/
│   ├── index.html               # Menú principal con dos botones
│   ├── ejercicio1.html          # Formulario de compra de tarros de pintura (Ejercicio 1)
│   ├── resultado1.html          # Resultado: totales y descuento
│   ├── ejercicio2.html          # Formulario de verificación de usuarios (Ejercicio 2)
│   └── resultado2.html          # Resultado: mensaje de bienvenida o error
└── static/
    └── estilos.css              # Hoja de estilos
```

## Requisitos

- Python 3.10 o superior
- pip

## Notas

Antes de ejecutar, instala las dependencias:

   ```
   pip install -r requirements.txt
   ```

## Acerca de los ejercicios

- **Ejercicio 1:** Formulario que simula el total de una compra de tarros de pintura en base a la aplicación de un descuento según la edad: 18-30 años = 15%, sobre 30 años = 25%, menores de 18 años = sin descuento.

- **Ejercicio 2:** Formulario de verificación de usuarios registrados en diccionario {'juan': 'admin', 'pepe': 'user'} con mensaje según reconoce al usuario o no.