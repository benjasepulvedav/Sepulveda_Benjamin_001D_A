from os import system
system ('cls')

juegos = {  
}
inventario = {

}
# funciones de validacion:

def validar_codigo(codigo):
    return codigo != ""

def  validar_titulo(titulo):
    return titulo != ""

def validar_plataforma(plataforma):
    return plataforma != ""

def validar_genero(genero):
    return genero != ""

def validar_clasificacion(clasificacion):
    clasificacion = clasificacion.upper()
    return clasificacion in ["E", "T", "M"]

def validar_multiplayer(multiplayer):
    multiplayer = multiplayer.lower()
    return multiplayer in ["s","n"]

def validar_editor(editor):
    return editor != ""

def validar_precio(precio):
    return precio > 0        

def validar_stock(stock):
    return stock >= 0

def menu_principal():
    print("""
          ======MENU PRUNCIPAL======= 
          1. Stock por plataforma
          2. Busqueda de juegos por rango de precio
          3. Actualizar precio de juego
          4. Agregar juego
          5. ELiminar juego
          6. Salir
          """)
    
    
def leer_opcion():
    while True:
        try:
            opcion=int(input("Ingrese la opcion que necesita: "))
            if opcion not in [1,2,3,4,5,6]:
                return 0
            return opcion
        except(ValueError):
            print("Seleccione una opcion valida.")
            return 0

#funciones principales

def stock_plataforma(plataforma, plataforma_buscada, juegos, inventario):
    total = 0
    for codigo in juegos:
        plataforma = juegos[codigo][1]
        stock_disponible = inventario[codigo][1]
        if plataforma.lower() == plataforma_buscada.lower():
            total == stock_disponible
        print(f"El total de stock diponible es: {total}")
    
def busqueda_precio(codigo, p_min, p_max, juegos, inventario):
    lista_encontrados = []
    for codigo in juegos:
        titulo = juegos[codigo][0]
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]   
        if precio > p_min >= 0 and p_min <= p_max and stock > 0:
            titulo_codigo =(f"{titulo} -- {codigo}")
            
    lista_encontrados.append(titulo_codigo)
    
    if len(lista_encontrados) == 0:
        print("No hay juegos en ese rngo de precio")
        return
    lista_encontrados.sort()
    print(f"Los juegos encontrados son: {lista_encontrados}") 

    
    
def buscar_codigo(codigo, inventario):
    for c in inventario:
        if c.upper()==codigo.upper():
            return True
    return False

def actualizar_precio(codigo, nuevo_precio, inventario):
    if buscar_codigo(codigo, inventario):
        inventario[codigo.upper()][0] = nuevo_precio
        return True
    return False

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer_bool:bool, editor, precio, stock, juegos, inventario):
    existe_codigo = buscar_codigo(codigo, inventario)
    codigo = codigo.upper()
    if existe_codigo:
        return False
    else:
        juegos[codigo] = [codigo, titulo, plataforma, genero, clasificacion.upper(), multiplayer_bool, editor]
        inventario[codigo] = [precio,stock]
        return True


def eliminar_juego(codigo, juegos, inventario):
    if buscar_codigo(codigo, inventario):
        codigo_c = codigo.upper()
        existe = buscar_codigo(codigo, inventario)
        if existe:
            del juegos[codigo_c]
            del inventario[codigo_c]
            return True
        else:
            return False

while True:
    menu_principal()
    opcion=leer_opcion()
    if opcion == 1:
        plataforma=input("Ingrese plataforma a consultar: ")
        stock_plataforma(plataforma, juegos, inventario)
    elif opcion == 2:
         while True:
                 try:
                  precio_min=int(input("Ingrese el precio minimo: "))
                  precio_max=int(input("Ingrese el precio maximo: "))
                  p_min = int(precio_min)
                  p_max = int(precio_max)
                  break
                 except(ValueError):
                    print("Debe ingresar un numero valido")
                 continue
         busqueda_precio(codigo, p_min, p_max, juegos, inventario)
    elif opcion == 3:
        respuesta=="s"
        while respuesta == "s":
            codigo = input("Ingrese codigo del juego: ")
            try:
                nuevo_precio = int(input(" "))
                if not validar_precio(nuevo_precio):
                    print("Precio invalido")
                    continue
            except(ValueError):
                print("Ingrese un numero valido")
                continue
            actualizado = actualizar_precio(codigo, nuevo_precio, inventario)
            if actualizado:
                print("Precio actualizado")
            else:
                print("El Codigo no existe")
            respuesta = input("¿Desea actualizar el otro precio? s/n").lower()
            
    elif opcion == 4:
        codigo = input("Ingrese el codigo del juego: ")
        if not validar_codigo(codigo):
            print("Codigo invalido")
            continue
        titulo = input("Ingrese el titulo del juego: ")
        if not validar_titulo(titulo):
            print("Titulo invalido")
            continue
        plataforma = input("Ingrese la plataforma del juego: ")
        if not validar_plataforma(plataforma):
            print("Plataforma invalida")
            continue
        genero = input("Ingrese el genero del juego: ")
        if not validar_genero(genero):
            print("Genero invalido")
            continue
        clasificacion = input("Ingrese la clasificacion del juego: E, T, M: ")
        if not validar_clasificacion(clasificacion):
            print("Clasificacion invalido")
            continue
        multiplayer = input("¿El juego es multijugador' s/n")
        if not validar_multiplayer(multiplayer):
                print("Multipayer invalido")
                continue
        multiplayer_bool = (multiplayer.lower()== "s")
        editor = input("Ingrese el editor del juego: ")
        if not validar_editor(editor):
            continue
        try:
            precio = int(input("Ingrese el precio del juego: "))
            if not validar_precio(precio):
                print("Precio invalido")
                continue
            stock = int(input("Ingrese el stock del juego: "))
            if not validar_stock(stock):
                print("Stock invalido")
                continue
        except(ValueError):
            print("Ingresa un numero valido")
        agregado = agregar_juego(codigo, titulo, plataforma, genero, clasificacion,
                                 multiplayer_bool,editor, precio, stock, juegos, inventario)
        
        if agregado == True:
            print("Juego ya agregado")
        else:
            print("El juego no se agrego")
            
    elif opcion == 5:
        codigo_eliminar = input("Ingrese el codigo del juego que quiere eliminar: ")
        eliminado = eliminar_juego(codigo_eliminar, juegos, inventario)
        if eliminado:
            print("El juego ha sido eliminado con exito.")
        else:
            print("El juego no se ha podido eliminar :()")
        
    elif opcion == 6:
        print("Gracias por usar el programa")
        break
    else:
        print("Ingrese una opcion correcta.")