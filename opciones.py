import json

tiendaDB = []
inventario= {}
def cargarInventario(datos):
    try:
        with open('datos.json','r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("No se encontró el archivo.")
        return []

def pedirDatos():
    print("####################")
    print("## Nuevo producto ##")
    print("####################")
    print("Ingrese los datos del producto: ")

    nombreProducto = input("Nombre del producto: ")
    precio = float(input("Ingrese el precio: $"))
    cantidad = int(input("Ingrese el stock: "))
    
    try:
        inventario = {"nombre":nombreProducto, "precio": precio, "cantidad": cantidad}
        tiendaDB.append(inventario)
    except precio < 0 or cantidad < 0 or TypeError:
            print ("Escriba un numero valido")
    return


def listarDatos():
    try:
        for inventario in tiendaDB:
            print(inventario["nombre"]) 
    except

def actualizarStock():


def guardarDatos(tiendaDB):
    with open('inventario.json', 'w') as f:
        json.dump(tiendaDB, f, indent=4)



def menuPrincipal():
    datos = cargarInventario()
    while True:
        print("##########################")
        print("### TechStore Campus  ####")
        print("##########################")
        print("========= MENU ===========")
        print("1). Agregar producto.")
        print("2). Actualizar Stock.")
        print("3). Mostrar inventario.")
        print("4). Guardar y Salir.")
        op = input('Seleccione una opción:  ')
        
        if op == "1":
            pedirDatos()
        elif op == "2":
            actualizarStock()
        elif op == "3":
            listarDatos()
        elif op == "4":
            guardarDatos()
            print("Adios!")
        break
