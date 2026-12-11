# PERMITE VERIFICAR SALIDAS.
def VERIFICA_SALIDAS():
    while True:
            import os
            from dotenv import load_dotenv
            import mysql.connector
            from datetime import datetime

            # LIBRERIAS IMPORTADAS PARA QUE *EL .EXE FUNCIONE EN COMPUTADORES SIN PYTHON.
            import sys
            import mysql.connector
            import mysql.connector.plugins.mysql_native_password
            import mysql.connector.locales.eng
            import cryptography
            import certifi
            import win32security
            if getattr(sys, "frozen", False):
                ruta_base = sys._MEIPASS
            else:
                ruta_base = os.path.dirname(os.path.abspath(__file__))

            # LECTURA DEL .VNV
            if getattr(sys, "frozen", False):
                load_dotenv(os.path.join(ruta_base, ".env"))
            else:
                load_dotenv(r"C:\Users\Usuario\OneDrive\Documentos\.Codigos\.env")

            # CONEXION MySQL.
            connection = {
                'user': os.environ.get('DB_USER'),
                'password': os.environ.get('DB_PASSWORD'),
                'host': os.environ.get('DB_HOST'),
                'database': os.environ.get('DB_NAME'),
                'port': 3306}

            # MENU.
            print('\nVERIFICADOR DE SALIDAS.')
            orden = input('#Orden: ')

            with mysql.connector.connect(**connection) as conn:
                cur = conn.cursor()

                cur.execute('SELECT fecha, fecha_de_salida FROM _ingresos_y_salidas WHERE numero_de_orden = %s LIMIT 1', (orden,))
                fechas = cur.fetchone()

                if fechas:
                    print('\033[92mA ESTE NUMERO DE ORDEN YA SE LE HA ASIGNADO UNA FECHA DE SALIDA\033[0m')
                    print(f'INGRESO: {fechas[0]}')
                    print(f'SALIDA: {fechas[1]}')
                else:
                    print('\033[91mA ESTE NUMRO DE ORDEN AUN NO SE LE HA DADO SALIDA.\033[0m')

# SE EJECUTA LA DEF
VERIFICA_SALIDAS()