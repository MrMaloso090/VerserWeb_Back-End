def ELIMINAR_UN_CLIENTE():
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
        print('PARA ELIMINAR EL CLIENTE, INGRESE LOS SIGUIENTES DATOS:\n')
        nombre_cliente = input(' NOMBRE DEL CLIENTE: ')

        # CONEXION CON LA BASE DE DATOS.
        with mysql.connector.connect(**connection) as conn:
            cur = conn.cursor()

            # FILTRA SI NO ENCUENTRA EL CLIENTE INGRESADO.
            cur.execute('SELECT 1 FROM _systema_web_clientes WHERE clientes= %s', (nombre_cliente,))
            if not cur.fetchone():
                print(f'EL CLIENTE {nombre_cliente}, NO ESTA INGRESADA ENTRE LOS CLIENTES')
                continue

            # SI TODO SALIO, BIEN SE ELIMINA EL CLIENTE.
            cur.execute('DELETE FROM _systema_web_clientes WHERE clientes= %s', (nombre_cliente,))
            conn.commit()

        # SE FINALIZA CORRECTAMENTE LA FUNCION.
        print(f'EL CLIENTE {nombre_cliente}, FUE ELIMINADA')
        reinicio = input('PRESIONA ENTER, O ESCRIBE 1 Y LUEGO ENTER PARA REGRESAR AL MENU')
        if reinicio == '1':
           break
        else:
            continue