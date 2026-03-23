from MySQL import *

class Estudiantes:

    @staticmethod
    def ingresar_estudiante(cedula, nombre, apellido, calificacion):
        try:
            cone = MySQL.conexiondb()
            cursor = cone.cursor(dictionary=True)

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


class Aprovechamiento:

    @staticmethod
    def calcular_aprovechamiento(calificacion):

        if not calificacion:
            return {"error": "No hay calificación"}

        promedio = sum(calificacion) / len(calificacion)

        if promedio >= 90:
            nivel = "Excelente"
        elif promedio >= 80:
            nivel = "Bueno"
        elif promedio >= 70:
            nivel = "Regular"
        else:
            nivel = "Deficiente"

        return {
            "promedio": promedio,
            "aprovechamiento": nivel
        }
    
# Calcular aprobado o reprobado con el nombre de la clase aprobado_reprobado y el método calcular_aprobado_reprobado, que reciba una lista de calificaciones y devuelva una lista con "Aprobado" o "Reprobado" según corresponda.

class aprobado_reprobado:
    @staticmethod
    def calcular_aprobado_reprobado(calificacion):
        if not calificacion:
            return {"error": "No hay calificación"}

        resultado = []
        for cal in calificacion:
            if cal >= 70:
                resultado.append(f"el estudiante con calificación {cal} está aprobado")
            else:
                resultado.append(f"el estudiante con calificación {cal} está reprobado")

        return resultado    

class nombre_aprobados:
    @staticmethod
    def calcular_nombre_aprobados(estudiantes):
        if not estudiantes:
            return {"error": "No hay estudiantes"}

        aprobados = []
        for estudiante in estudiantes:
            cal = int(estudiante["calificacion"])

            if cal >= 70:
                aprobados.append(f"El estudiante {estudiante['nombre']} {estudiante['apellido']} está aprobado")
            else:
                aprobados.append(f"El estudiante {estudiante['nombre']} {estudiante['apellido']} está reprobado")

        return aprobados

estudiantes = Estudiantes.obtener_estudiantes()

notas = []
for e in estudiantes: 
    notas.append(int(e["calificacion"]))

resultado = Aprovechamiento.calcular_aprovechamiento(notas)
resultado2 = aprobado_reprobado.calcular_aprobado_reprobado(notas)
resultado3 = nombre_aprobados.calcular_nombre_aprobados(estudiantes)

print(resultado)
print(resultado2)
print(resultado3)