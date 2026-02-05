import json #-------------Primero importo las librerias

tiendaDB = [] #-----------Aqui defino las variables para la lista y el diccionario
inventario= {}

def cargarInventario(datos):  #Esta sera la funcion que cargue el archivo json al abrir el programa
    try:
        with open('datos.json','r') as f:
            return json.load(f)
    except FileNotFoundError:         #--------- uso try/excetp para atrapar el error en caso de no encontrarse o que no exista el json.
        print("No se encontró el archivo.")
        return []

def pedirDatos():           #---------------Este es el menu para la opcion 1 
    print("####################")
    print("## Nuevo producto ##")
    print("####################")
    print("Ingrese los datos del producto: ")

    nombreProducto = input("Nombre del producto: ") #----------------- Aqui solicito los datos y les asigno una variable
    precio = float(input("Ingrese el precio: $"))
    cantidad = int(input("Ingrese el stock: "))
    
    try:                                            #-------- Para posteriormente agregarlos a un diccionario y guardarlo en una lista.
        inventario = {"nombre":nombreProducto, "precio": precio, "cantidad": cantidad}
        tiendaDB.append(inventario)
    except precio < 0 or cantidad < 0 or TypeError: #--------- En este try/except busco evitar el error del usuario al ingresar mal un dato
            print ("Escriba un numero valido")
    return


def listarDatos(): #------------------- Funcion para mostrar los datos ingresados
    try:
        for inventario in tiendaDB:
            print(inventario["nombre"]) 
    except

def actualizarStock():


def guardarDatos(tiendaDB): #----------------- En esta funcion busco guardar los datos que se inserten en el json
    with open('inventario.json', 'w') as f:
        json.dump(tiendaDB, f, indent=4)



def menuPrincipal():    #------------------ Esta viene siendo la funcion que ejecuta todo el menu principal
    datos = cargarInventario() #-----------Aqui llamo a la funcion de cargarInventario para cargar el json al ejecutarse el programa
    while True:              #------------- Uso un ciclo while para la ejecucion del menu
        print("##########################")
        print("### TechStore Campus  ####")
        print("##########################")
        print("========= MENU ===========")
        print("1). Agregar producto.")
        print("2). Actualizar Stock.")
        print("3). Mostrar inventario.")
        print("4). Guardar y Salir.")
        op = input('Seleccione una opción:  ')
        
        if op == "1":      #--------------- Se navega por el menu mediante condicionales.
            pedirDatos()
        elif op == "2":
            actualizarStock()
        elif op == "3":
            listarDatos()
        elif op == "4":
            guardarDatos() #------- Antes de salir se ejecuta la funcion para guardar los datos.
            print("Adios!")
            break #------------- Finalmente se cierra el ciclo al seleccionar la opcion 4.
