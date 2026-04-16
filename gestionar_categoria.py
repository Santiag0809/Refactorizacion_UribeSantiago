from validaciones import validar_menu, validar_texto, validar_entero
from gestionar_json import *


NOMBRE_ARCHIVO='categorias.json'

def guardar_categoria():
    registros=cargar(NOMBRE_ARCHIVO)
    diccionario={}
    diccionario['id']=generar_id(registros)
    diccionario['nombre']=validar_texto('Ingrese la categoria de la herramienta: ',1,30)
    registros.append(diccionario)
    guardar(NOMBRE_ARCHIVO,registros)
    print('DATOS GUARDADOS CORRECTAMENTE!')

def listar_categoria():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No hay categorías registradas.")
        return
    for elemento in registros:
        print(f'''
            *********************************************************
            id:             {elemento.get('id', 'clave erronea')}
            categoria:      {elemento.get('nombre', 'clave erronea')}
            ''')

def buscar_por_id(id, registros):
    """Busca una categoría por ID en los registros."""
    for elemento in registros:
        if elemento.get('id', 'clave no encontrada') == id:
            return elemento
    return None

def mostrar_categoria(elemento):
    """Muestra los detalles de una categoría."""
    print(f'''
        ****************************
        ID:             {elemento.get('id', 'clave erronea')}
        Categoria:      {elemento.get('nombre', 'clave erronea')}
        ''')

def buscar_categoria():
    registros=cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede buscar porque no hay registros')
    else:
        id=validar_entero("Ingrese el id a buscar: ")
        for elemento in registros:
            if elemento.get('id', 'clave no encontrada')==id:
                print(f'''
                    ****************************
                    ID:             {elemento.get('id','clave erronea')}
                    Categoria:      {elemento.get('nombre','clave erronea')}
                    ''')
                return
        print('NO SE ENCONTRÓ EL ID: ',id)

def validar_categoria(id):
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede validar porque no hay registros')
        return False

    elemento = buscar_por_id(id, registros)
    if elemento:
        return {
            'id': elemento.get('id', 'clave no encontrada'),
            'categoria': elemento.get('nombre', 'clave no encontrada')
        }
    return False

def actualizar_categoria():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede actualizar porque no hay registros')
        return

    listar_categoria()
    id = validar_entero("Ingrese el id a actualizar: ")
    elemento = buscar_por_id(id, registros)
    if elemento:
        op_actualizar = validar_menu('''
                            1. Nombre Categoria.
                            2. Cancelar   
                                ''', 1, 2)
        match op_actualizar:
            case 1:
                elemento['nombre'] = validar_texto('Ingrese la categoria: ', 1, 20)
                guardar(NOMBRE_ARCHIVO, registros)
                print('DATO ACTUALIZADO!')
            case 2:
                print('Operación cancelada!')
    else:
        print('NO SE ENCONTRÓ EL ID:', id)

def eliminar_categoria():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede eliminar porque no hay registros')
        return

    listar_categoria()
    id = validar_entero("Ingrese el id a eliminar: ")
    elemento = buscar_por_id(id, registros)
    if elemento:
        print(f'''{elemento.get('nombre', 'clave no encontrada')} ya no está entre nosotros!''')
        registros.remove(elemento)
        guardar(NOMBRE_ARCHIVO, registros)
    else:
        print('NO SE ENCONTRÓ EL ID:', id)