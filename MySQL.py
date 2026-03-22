import mysql.connector

class MySQL:

    @staticmethod
    def conexiondb():
        try:
            connection = mysql.connector.connect(
                host="127.0.0.1",
                user="root",
                password="bge11101998@",
                database="registro",
                port=3306
            )

            if connection.is_connected():
                print('Connected to MySQL database')
                return connection   # 🔥 AQUÍ ESTÁ LA CLAVE

        except mysql.connector.Error as e:
            print(f'Error connecting to MySQL database: {e}')
            return None
        





