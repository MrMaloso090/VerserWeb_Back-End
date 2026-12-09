def BORRAR_UN_REPROCESO():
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
        print('PARA ELIMINAR EL REPROCESO, INGRESE LOS SIGUIENTES DATOS:\n')
        numero_de_orden = int(input(' NUMERO DE ORDEN: '))
        fecha = input(' FECHA (YYYY/MM/DD): ')
        hora = input(' HORA (HH:MM): ')

        # CORREXION DE LA FECHA.
        fecha_completa = f'{fecha} {hora}'
        fecha_completa = datetime.strptime(fecha_completa, "%Y/%m/%d %H:%M")

        # CONEXION CON LA BASE DE DATOS.
        with mysql.connector.connect(**connection) as conn:
            cur = conn.cursor()

            # FILTRA SI NO ENCUENTRA EL REPROCESO INGRESADO.
            cur.execute('SELECT 1 FROM _reprocesos WHERE numero_de_orden= %s AND WHERE fecha= %s', (numero_de_orden, fecha_completa))
            if not cur.fetchone():
                print(f'LA ORDEN {numero_de_orden}-{fecha}-{hora}, NO ESTA INGRESADA ENTRE LOS REPROCESOS')
                continue

            # SI TODO SALIO, BIEN SE ELIMINA EL REPROCESO.
            cur.execute('DELETE FROM _reprocesos WHERE numero_de_orden= %s AND WHERE fecha= %s', (numero_de_orden, fecha_completa))
            conn.commit()

        # SE FINALIZA CORRECTAMENTE LA FUNCION.
        print(f'LA ORDEN {numero_de_orden}-{fecha}-{hora}, FUE ELIMINADA')
        reinicio = input('PRESIONA ENTER, O ESCRIBE 1 Y LUEGO ENTER PARA REGRESAR AL MENU')
        if reinicio == '1':
           break
        else:
            continue