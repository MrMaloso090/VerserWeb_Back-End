from agregar_salida import AGREGAR_UNA_SALIDA
from borrar_danno import BORRAR_UN_DANNO
from borrar_ingreso import BORRAR_UN_INGRESO
from borrar_reproceso import BORRAR_UN_REPROCESO
from borrar_salida import BORRAR_UNA_SALIDA
from eliminar_cliente import ELIMINAR_UN_CLIENTE
from eliminar_responsable_de_dannos import ELIMINAR_UN_RESPONSABLE_DE_DANNOS
from nuevo_cliente import NUEVO_CLIENTE
from nuevo_responsable_de_dannos import NUEVO_RESPONSABLE_DE_DANNOS
from remplazar_cliente import REMPLAZAR_UN_CLIENTE

import os

# MENU PRINCIPAL.
os.system('cls')
while True:
    print('\n================================================================')
    print('PARA INGRESAR A ESTA APP, ES NECESARIO QUE DIGITE SU CONTRASENNA.')
    print('================================================================\n')
    contrasenna = input('CODIGO DE ADMINISTRADOR: ')
    if contrasenna != '256256':
        os.system('cls')
        print('CODIGO INCORRECTO')
        continue
    else:
        break

while True:
    # OPCIONES.
    os.system('cls')
    print('\n' \
    '=======================================\n'
    '1. AGREGAR UNA SALIDA (O CAMBIARLA)\n' \
    '\n' \
    '2. BORRAR UN INGRESO\n' \
    '3. BORRAR UNA SALIDA\n' \
    '4. BORRAR UN REPROCESO\n' \
    '5. BORRAR UN DANNO\n' \
    '\n' \
    '6. ELIMINAR UN CLIENTE\n' \
    '7. ELIMINAR UN RESPONSABLE DE DANNOS\n' \
    '\n' \
    '8. CREAR UN NUEVO CLIENTE\n' \
    '9. CREAR UN NUEVO RESPONSABLE DE DANNOS\n' \
    '\n' \
    '10. REMPLAZAR UN CLIENTE EN UNA ORDEN\n' \
    '=======================================\n')

    eleccion = input('ElECCION:')
    os.system('cls')

    if eleccion == '1':
        AGREGAR_UNA_SALIDA()
    elif eleccion == '2':
        BORRAR_UN_INGRESO()
    elif eleccion == '3':
        BORRAR_UNA_SALIDA()
    elif eleccion == '4':
        BORRAR_UN_REPROCESO
    elif eleccion == '5':
        BORRAR_UN_DANNO()
    elif eleccion == '6':
        ELIMINAR_UN_CLIENTE()
    elif eleccion == '7':
        ELIMINAR_UN_RESPONSABLE_DE_DANNOS()
    elif eleccion == '8':
        NUEVO_CLIENTE()
    elif eleccion == '9':
        NUEVO_RESPONSABLE_DE_DANNOS
    elif eleccion == '10':
        REMPLAZAR_UN_CLIENTE()
    else:
        print('LA ELECCION INGRESADA ES INVALIDA')
        input('PRESS ENTER')
        continue