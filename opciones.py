import json

def cargarInventario(datos):
    try:
        with open('datos.json','r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def pedirDatos():
    print("####################")
    print("## Nuevo producto ##")
    print("####################")
    print("Ingrese los datos del producto: ")

    nombreProducto = input("Nombre del producto: ")
    precio = float(input("Ingrese el precio: $"))
    cantidad = int(input("Ingrese el stock: "))
    
    if precio < 0 or cantidad < 0:
            print ("Escriba una opción valida")
    try:
        inventario = {"nombre":nombreProducto, "precio": precio, "cantidad": cantidad}
        tiendaBD = []
        tiendaBD.append(inventario)
    except :



def listarDatos():


def actualizarStock():


def guardarDatos(lista):
    with open('inventario.json', 'w') as f:
        json.dump(lista, f, indent=4)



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
            
        elif op == "4":
            guardarDatos()
            print("Adios!")
        break
