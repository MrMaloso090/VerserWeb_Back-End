def REMPLAZAR_UN_CLIENTE():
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
        print('INGRESA LOS SIGUIENTES DATOS PARA REMPLAZAR EL CLIENTE EN UNA ORDEN:\n')
        numero_de_orden = input('  NUMERO DE ORDEN: ')
        actualizacion_del_cliente = input(' NUEVO CLIENTE: ')

        # CONECCION CON LA BASE DE DATOS.
        with mysql.connector.connect(**connection) as conn:
            cur = conn.cursor()

            # FILTRA SI NO EXISTE EL NUMERO DE ORDEN.
            cur.execute('SELECT 1 FROM _ingresos_y_salidas WHERE numero_de_orden = %s', (numero_de_orden,))
            if not cur.fetchone():
                print(f'LA ORDEN #{numero_de_orden} NO EXISTE')
                continue

            # FILTRA SI NO EXISTE EL CLIENTE.
            cur.execute('SELECT 1 FROM _systema_web_clientes WHERE clientes = %s', (actualizacion_del_cliente,))
            if not cur.fetchone():
                print(f'EL CLIENTE {actualizacion_del_cliente}, NO ESTA ENTRE LOS CLIENTES EN EL SISTEMA')
                continue

            # INSERTA O IGNORA EL CLIENTE DESEADO.
            cur.execute('INSERT IGNORE INTO cliente (cliente) VALUES (%s)', (actualizacion_del_cliente,))

            # SE TOMA EL ID DEL CLIENTE DESEADO.
            cur.execute('SELECT id FROM cliente WHERE cliente = %s', (actualizacion_del_cliente,))
            id = cur.fetchone()[0]

            # REMPLAZA EL ID ANTERIOR POR EL ID DEL CLIENTE DESEADO.
            cur.execute('UPDATE _ingresos_y_salidas SET id_cliente = %s WHERE numero_de_orden = %s', (id, numero_de_orden))
            conn.commit()

        # SE FINALIZA CORRECTAMENTE LA FUNCION.
        print(f'EL CLIENTE DESEADO {actualizacion_del_cliente}, REMPLAZO AL ANTERIOR')
        reinicio = input('PRESIONA ENTER PARA CONTINUAR, O ESCRIBE 1 Y LUEGO ENTER PARA REGRESAR AL MENU')
        if reinicio == '1':
           break
        else:
            continue