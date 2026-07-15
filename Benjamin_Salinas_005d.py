#DICCIONARIOS
peliculas={}
cartelera={}
#VALIDACIONES

def validar_titulo(titulo):
    if titulo == "":
        print("El titulo no debe estar vacío.")
        return False
    return True


def validar_genero(genero):
    if genero =="":
        print("El genero no puede estar vacío.")
        return False
    return True


def validar_duracion_min(duracion_min):
    if duracion_min <= 0:
        print("La duración debe ser un número entero positivo")
        return False
    return True


def validar_clasificacion(clasificacion):
    if clasificacion not in ["A", "B", "C"]:
        return False
    return True


def validar_idioma(idioma):
    if idioma =="":
        print("El idioma puede estar vacío.")
        return False
    return True


def validar_es_3d(es_3d):
    if es_3d not in ["s","n"]:
        print("Debe ser s/n")


def validar_precio(precio):
    if precio <= 0:
        print("El precio debe ser mayor a cero.")
        return False
    return True


def validar_cupo(cupo):
    if cupo <= 0:
        print("El cupo debe ser un entero positivo.")

#BUSQUEDA_DE_CODIGO

def buscar_codigo(codigo):
    if codigo in peliculas:
        return False
    return True


def validar_nuevo_codigo(codigo):
    for codigo in peliculas:
            if codigo in peliculas:
                return True
            else:
                return False

#FUNCION_LEER_OPCION

def leer_opcion_menu():
    try:
        opcion=int(input("Ingrese una opción del menú: "))
        if opcion <= 0 and 6 < opcion:
            print("¡Debe elegir una opción válida!")
            return
        return opcion
    except ValueError:
        print("Debe ingresar un número de opción disponible.")


#FUNCIONES_GENERALES

def cupos_por_genero(peliculas):
    genero=input("Ingrese el genero de peliculas que desea buscar: ").lower().strip()
    if not validar_genero(genero):
        return
    else:
        for codigo, datos in peliculas.items():
            if datos["genero"]== genero:
                print(codigo, peliculas)

#CORREGIR
def busqueda_por_precio(cartelera):
    try:
        precio=float(input("Ingrese el precio de la película: "))
        if not validar_precio(precio):
            return
        else:
            if cartelera["precio"]<=precio:
                print(cartelera["precio"])
    except ValueError:
        print("Debe ingresar un número positivo.")

#CORREGIR
def actualizar_precio_de_pelicula(cartelera,peliculas):
    codigo=input("Ingrese el codigo de la película: ").strip()
    if not buscar_codigo(codigo,peliculas):
        return
    else:
        try:
            precio=float(input("Ingrese el nuevo precio: "))
            if not validar_precio(precio):
                return
            else:
                cartelera["precio"]=precio
                print(cartelera["precio"])
        except ValueError:
            print("Debe ingresar un número positivo.")

            
def agregar_pelicula(peliculas, cartelera):
    codigo=input("Ingrese un código para la película: ").strip().lower()
    if not validar_nuevo_codigo(codigo):
        try:
            precio=float(input("Ingrese el precio de la película"))
            if not validar_precio(precio):
                return
        except ValueError:
            print("Debe ingresar un número positivo.")
            return
        
        titulo=input("Ingrese el título de la película: ").strip().lower()
        if not validar_titulo(titulo):
            return
        
        genero=input("Ingrese el genero de la película: ").strip().lower()
        if not validar_genero(genero):
            return
        
        try:
            duracion_min=int(input("Ingrese la duración de la película en minutos: "))
            if not validar_duracion_min:
                return
        except ValueError:
            print("Debe ingresar un número entero positivo.")
            return
        
        idioma=input("Ingresa el idioma de la película: ").strip().lower()
        if not validar_idioma(idioma):
            return
        
        es_3d=input("¿La película es 3d?").strip().lower()
        if not validar_es_3d(es_3d):
            return
        
        clasificacion=input("Ingrese la clasificación de la película (A,B,C)").strip().upper()
        if not validar_clasificacion(clasificacion):
            return
        
        try:
            cupo=int(input("Ingrese el cupo de la película: "))
            if not validar_cupo(cupo):
                return
        except ValueError:
            print("Debe ingresar un número entero positivo.")
            return
        
        

        peliculas[codigo]={
            "titulo": titulo,
            "genero": genero,
            "duracion_min": duracion_min,
            "clasificacion": clasificacion,
            "idioma": idioma,
            "es_3d": es_3d,
        }
        cartelera[codigo]={
            "precio": precio,
            "cupo": cupo
        }
        
        
    else:
        print("Este codigo existe.")
        return
        
#CORREGIR
def eliminar_pelicula(peliculas, cartelera):
    codigo=input("Ingrese el código de la película que desea eliminar: ").strip().lower()
    registro=buscar_codigo(codigo)
    if registro:
        del peliculas[codigo]
        del cartelera[codigo]
        print("Película eliminada éxitosamente.")

    else:
        return
        
    

#MOSTRAR_MENU

def mostrar_menu(peliculas, cartelera):
    while True:
        print("=========MENU PRINCIPAL=========")
        print("1.- Cupos por género")
        print("2.- Búsqueda de películas por rango de precio")
        print("3.- Actualizar precio de película")
        print("4.- Agregar película")
        print("5.- Eliminar película")
        print("6.- Salir")
        print("================================")

        opcion=leer_opcion_menu()
        match opcion:
            case 1:
                cupos_por_genero(peliculas)
            case 2:
                busqueda_por_precio(cartelera)
            case 3:
                actualizar_precio_de_pelicula(cartelera,peliculas)
            case 4:
                agregar_pelicula(peliculas, cartelera)
            case 5:
                eliminar_pelicula(peliculas, cartelera)
            case 6:
                print("Saliendo del sistema...")
                break
            


#CODIGO EN FUNCIONAMIENTO

mostrar_menu(peliculas, cartelera)
