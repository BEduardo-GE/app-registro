#Prueba de frontend con flask, se importan las funciones necesarias para eliminar y actualizar estudiantes desde la base de datos, así como la clase Estudiantes para obtener la lista de estudiantes.
import requests

data = {
    "cedula": input("Ingrese cédula: "),
    "nombre": input("Ingrese nombre: "),
    "apellido": input("Ingrese apellido: "),
    "calificacion": int(input("Ingrese calificación: "))
}

respuesta = requests.post(
    "http://127.0.0.1:5000/estudiantes",
    json=data
)

print(respuesta.json())
