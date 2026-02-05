import json

def cargarInventario(datos):
    try:
        with open('datos.json','r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def pedirDatos():

def guardarDatos(lista):
    with open('inventario.json', 'w') as f:
        json.dump(lista, f, indent=4)


def menuPrincipal():
    datos = cargarInventario()