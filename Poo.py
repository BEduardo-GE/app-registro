from MySQL import *

class Estudiantes:

    @staticmethod
    def ingresar_estudiante(cedula, nombre, apellido, calificacion):
        try:
            cone = MySQL.conexiondb()
            cursor = cone.cursor()

            sql = "INSERT INTO estudiantes (cedula, nombre, apellido, calificacion) VALUES (%s, %s, %s, %s)"
            valores = (cedula, nombre, apellido, calificacion)

            cursor.execute(sql, valores)
            cone.commit()

            return {"mensaje": "Estudiante ingresado correctamente"}

        except Exception as e:
            print("error:", e)
            return {"error": str(e)}

        finally:
            if "cursor" in locals():
                cursor.close()
            if "cone" in locals() and cone is not None:
                cone.close()

    @staticmethod
    def obtener_estudiantes():
        try:
            cone = MySQL.conexiondb()
            cursor = cone.cursor()

            sql = "SELECT * FROM estudiantes"
            cursor.execute(sql)
            resultados = cursor.fetchall()

            lista = []
            for fila in resultados:
                estudiante = {
                    "id": fila[0],
                    "cedula": fila[1],
                    "nombre": fila[2],
                    "apellido": fila[3],
                    "calificacion": fila[4]
                }
                lista.append(estudiante)

            return lista

        except Exception as e:
            print("error:", e)
            return {"error": str(e)}

        finally:
            if "cursor" in locals():
                cursor.close()
            if "cone" in locals() and cone is not None:
                cone.close()




    


#estudiantes.ingresar_estudiante("987654321", "Carlos", "Perez", 90)
#estudiantes.ingresar_estudiante("456789123", "Ana", "Lopez", 95)
#estudiantes.ingresar_estudiante("789123456", "Maria", "Garcia", 80)
#estudiantes.ingresar_estudiante("321654987", "Luis", "Martinez", 88)

print(Estudiantes.obtener_estudiantes())