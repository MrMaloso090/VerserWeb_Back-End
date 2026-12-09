def AGREGAR_UNA_SALIDA():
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
            'port': 3306
        }

        # MENU
        print('INGRESA LOS SIGUIENTES DATOS PARA AGREGAR UNA FECHA DE SALIDA:\n')
        numero_de_orden = input('  NUMERO DE ORDEN: ')
        fecha_de_salida = input('  FECHA DE SALIDA (AAAA/MM/DD): ')
        print('\n')

        numero_de_orden = int(numero_de_orden)
        fecha_de_salida = datetime.strptime(fecha_de_salida, "%Y/%m/%d")

        # CONECCION CON LA BASE DE DATOS.
        with mysql.connector.connect(**connection) as conn:
            cur = conn.cursor()

            # FILTRA SI NO EXISTE EL NUMERO DE ORDEN.
            cur.execute('SELECT 1 FROM _ingresos_y_salidas WHERE numero_de_orden = %s',(numero_de_orden,))
            exist = cur.fetchone()
            if not exist:
                print(f'LA ORDEN #{numero_de_orden} NO EXISTE')
                continue

            # FILTRA SI LA FECHA DE SALIDA ES ANTERIOR A LA FECHA DE INGRESO
            cur.execute('SELECT fecha FROM _ingresos_y_salidas WHERE numero_de_orden = %s',(numero_de_orden,))
            fecha_de_ingreso = cur.fetchone()[0]
            fecha_de_ingreso = datetime.strptime(fecha_de_ingreso, "%Y-%m-%d %H:%M")
            tardanza = (fecha_de_salida.date() - fecha_de_ingreso.date()).days

            if tardanza < 0:
                print(f'LA FECHA DE SALIDA DE LA ORDEN #{numero_de_orden} ES ANTERIOR A LA FECHA DE ENTRADA.'
                      f'Ingreso: {fecha_de_ingreso}'
                      f'Salida: {fecha_de_salida}')
                continue

            # SI TODO SALIO BIEN, SE AGREGA LA FECHA DE SALIDA.
            cur.execute('UPDATE _ingresos_y_salidas SET fecha_de_salida = %s, tardanza = %s WHERE numero_de_orden = %s', (fecha_de_salida, tardanza, numero_de_orden))
            conn.commit()

        # SE FINALIZA CORRECTAMENTE LA FUNCION.
        print(f"LA ORDEN #{numero_de_orden} SE GUARDO CORRECTAMENTE")
        reinicio = input('PRESIONA ENTER PARA CONTINUAR, O ESCRIBE 1 Y LUEGO ENTER PARA REGRESAR AL MENU')
        if reinicio == '1':
           break
        else:
            continue