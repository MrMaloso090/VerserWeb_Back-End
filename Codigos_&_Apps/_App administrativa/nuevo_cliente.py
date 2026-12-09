def NUEVO_CLIENTE():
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
        print('PARA CREAR EL NUEVO CLIENTE, INGRESE LOS SIGUIENTES DATOS:\n')
        cliente_nuevo = input(' NOMBRE DEL NUEVO CLIENTE: ')

        # CONEXION CON LA BASE DE DATOS.
        with mysql.connector.connect(**connection) as conn:
            cur = conn.cursor()

            # FILTRA SI ENCUENTRA EL NUEVO CLIENTE INGRESADO.
            cur.execute('SELECT 1 FROM _systema_web_clientes WHERE clientes= %s', (cliente_nuevo,))
            if cur.fetchone():
                print(f'EL CLIENTE {cliente_nuevo}, YA ESTA INGRESADA ENTRE LOS CLIENTES')
                continue

            # SI TODO SALIO, BIEN SE CREA EL NUEVO CLIENTE.
            cur.execute('INSERT INTO _systema_web_clientes (clientes) VALUES (%s)', (cliente_nuevo,))
            conn.commit()

        # SE FINALIZA CORRECTAMENTE LA FUNCION.
        print(f'EL NUEVO CLIENTE {cliente_nuevo}, FUE CREADO')
        reinicio = input('PRESIONA ENTER, O ESCRIBE 1 Y LUEGO ENTER PARA REGRESAR AL MENU')
        if reinicio == '1':
           break
        else:
            continue