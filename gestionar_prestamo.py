from gestionar_json import *
from gestionar_usuario import listar_usuario, validar_usuario
from validaciones import validar_entero, validar_menu
from gestionar_herramienta import listar_herramienta, validar_herramienta
from transformaciones import solicitar_fecha_inicio, gestionar, rechazar
from datetime import timedelta

NOMBRE_ARCHIVO='prestamos.json'
def buscar_por_id(id, registros):
    """Busca un préstamo por ID en los registros."""
    for elemento in registros:
        if elemento.get('id', 'clave no encontrada') == id:
            return elemento
    return None

def mostrar_prestamo(elemento):
    """Muestra los detalles de un préstamo."""
    print(f'''
        ****************************
        ID:             {elemento.get('id', 'Clave no encontrada')}
        Usuario:        {elemento.get('usuario', 'Clave no encontrada').get('nombre', 'clave no encontrada')}
        ID Usuario:     {elemento.get('usuario', 'clave erronea').get('id', 'Clave no encontrada')}
        Herramienta:    {elemento.get('herramienta', 'clave erronea').get('nombre', 'Clave no encontrada')}
        ID Herramienta: {elemento.get('herramienta', 'Clave no encontrada').get('id', 'Clave no encontrada')}
        Fecha Inicio:   {elemento.get('fecha_inicio', 'Clave no encontrada')}
        Fecha Entrega:  {elemento.get('fecha_final', 'Clave no encontrada')}
        Cantidad:       {elemento.get('cantidad', 'Clave no encontrada')}
        Estado:         {elemento.get('estado', 'Clave no encontrada')}
        Observaciones:  {elemento.get('observaciones', 'Clave no encontrada')}
        ''')
    
def guardar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    diccionario = {}
    diccionario['id'] = generar_id(registros)
    listar_usuario()
    id_usuario = validar_entero('Ingrese el id del usuario: ')
    while not validar_usuario(id_usuario):
        id_usuario = validar_entero('Error, usuario no encontrado. Intente nuevamente: ')
    diccionario['usuario'] = validar_usuario(id_usuario)
    listar_herramienta()
    id_herramienta = validar_entero('Ingrese el id de la herramienta: ')
    while not validar_herramienta(id_herramienta):
        id_herramienta = validar_entero('Error, herramienta no encontrada. Intente nuevamente: ')
    diccionario['herramienta'] = validar_herramienta(id_herramienta)
    diccionario['cantidad'] = validar_entero('Ingrese la cantidad de herramientas a solicitar: ')
    diccionario['fecha_inicio'] = solicitar_fecha_inicio()
    dias = validar_entero('Ingrese la cantidad de días a usar la herramienta: ')
    diccionario['fecha_final'] = diccionario['fecha_inicio'] + timedelta(days=dias)
    diccionario['fecha_inicio'] = str(diccionario['fecha_inicio'])
    diccionario['fecha_final'] = str(diccionario['fecha_final'])
    diccionario['estado'] = 'En proceso'
    diccionario['observaciones'] = 'Pendiente'
    registros.append(diccionario)
    guardar(NOMBRE_ARCHIVO, registros)
    print('DATOS GUARDADOS CORRECTAMENTE!')
    print(f"SU ID ES {diccionario['id']}, POR FAVOR GUARDELO PARA HACER SEGUIMIENTO")

def listar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        mostrar_prestamo(elemento)

def consultar_prestamo():
    registros=cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No hay registros en este momento')
    else:
        id_usuario=validar_entero('Ingrese el id de su Usuario. Si no lo conoce contacte al administrador: ')
        for elemento in registros:
            if elemento.get('usuario','Clave no encontrada').get('id', 'id no encontrado') == id_usuario:
                print(f'''
                    ****************************
                    ID:             {elemento.get('id','Clave no encontrada')}
                    Usuario:        {elemento.get('usuario','Clave no encontrada').get('nombre','clave no encontrada')}
                    ID Usuario:     {elemento.get('usuario', 'clave erronea').get('id','Clave no encontrada')}
                    Herramienta:    {elemento.get('herramienta','clave erronea').get('nombre','Clave no encontrada')}
                    ID Herramienta: {elemento.get('herramienta','Clave no encontrada').get('id','Clave no encontrada')}
                    Fecha Inicio:   {elemento.get('fecha_inicio','Clave no encontrada')}
                    Fecha Entrega:  {elemento.get('fecha_final','Clave no encontrada')}
                    Cantidad:       {elemento.get('cantidad','Clave cantidad no encontrada')}
                    Estado:         {elemento.get('estado','Clave no encontrada')}
                    Observaciones:  {elemento.get('observaciones','Clave no encontrada')}
                    ''')

def buscar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede buscar porque no hay registros')
        return

    id = validar_entero("Ingrese el id a buscar: ")
    elemento = buscar_por_id(id, registros)
    if elemento:
        mostrar_prestamo(elemento)
    else:
        print('NO SE ENCONTRÓ EL ID:', id)

def gestionar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede gestionar porque no hay registros')
        return

    listar_prestamo()
    id_prestamo = validar_entero('Ingrese el id del prestamo a gestionar: ')
    elemento = buscar_por_id(id_prestamo, registros)
    if elemento:
        op_gestionar = validar_menu('''
                                    Seleccione que opción desea realizar con el prestamo:
                                    1. Gestionar
                                    2. Rechazar
                                    ''', 1, 2)
        match op_gestionar:
            case 1:
                gestionar(elemento['herramienta']['id'], elemento)
            case 2:
                rechazar(elemento)
        guardar(NOMBRE_ARCHIVO, registros)
    else:
        print('NO SE ENCONTRÓ EL ID:', id_prestamo)
                        
def eliminar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede eliminar porque no hay registros')
        return

    listar_prestamo()
    id = validar_entero("Ingrese el id a eliminar: ")
    elemento = buscar_por_id(id, registros)
    if elemento:
        print(f"{elemento.get('nombre', 'clave no encontrada')} ya no está entre nosotros!")
        registros.remove(elemento)
        guardar(NOMBRE_ARCHIVO, registros)
    else:
        print('NO SE ENCONTRÓ EL ID:', id)