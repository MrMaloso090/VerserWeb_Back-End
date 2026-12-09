def NUEVO_RESPONSABLE_DE_DANNOS():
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

        # LECTURA DEL .ENV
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
        print('PARA CREAR EL NUEVO RESPONSABLE DE DANNOS, INGRESE LOS SIGUIENTES DATOS:\n')
        responsable_de_dannos= input(' NOMBRE DEL NUEVO RESPONSABLE DE DANNOS: ')

        # CONEXION CON LA BASE DE DATOS.
        with mysql.connector.connect(**connection) as conn:
            cur = conn.cursor()

            # FILTRA SI ENCUENTRA EL NUEVO_RESPONSABLE DE DANNOS INGRESADO.
            cur.execute('SELECT 1 FROM _systema_web_dannos_responsables WHERE responsables= %s', (responsable_de_dannos,))
            if cur.fetchone():
                print(f'EL RESPONSABLE DE DANNOS {responsable_de_dannos}, YA ESTA INGRESADA ENTRE LOS RESPONSABLES DE DANNOS')
                continue

            # SI TODO SALIO, BIEN SE CREA EL NUEVO RESPONSABLE DE DANNOS.
            cur.execute('INSERT INTO _systema_web_dannos_responsables (responsables) VALUES (%s)', (responsable_de_dannos,))
            conn.commit()

        # SE FINALIZA CORRECTAMENTE LA FUNCION.
        print(f'EL NUEVO RESPONSABLE DE DANNOS {responsable_de_dannos}, FUE CREADO')
        reinicio = input('PRESIONA ENTER, O ESCRIBE 1 Y LUEGO ENTER PARA REGRESAR AL MENU')
        if reinicio == '1':
           break
        else:
            continue