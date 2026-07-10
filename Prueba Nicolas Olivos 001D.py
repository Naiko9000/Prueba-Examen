
def Leer_opcion():
    while True:

        print("========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("=====================================")

        try:
            selecionar_opcion = int(input("Favor ingresar una opcion valida del menu: "))
            if selecionar_opcion >= 1 and selecionar_opcion <= 6:
                print("Opcion selecionada con exito")
                return selecionar_opcion
            else:
                print("Favor ingresar una opcion valida")
        except ValueError:
            print("Favor ingresar una opcion valida")

def cupos_tipo(cupon, dic1, dic2):
    cupon = cupon.strip().lower()
    cantidad_plan_disponible = 0

    for llave_planes, unidad in dic1.items():
        if cupon == unidad[1]:
            for llave_inscripciones, inscripciones in dic2.items():
                if llave_planes == llave_inscripciones:
                    cantidad_plan_disponible = cantidad_plan_disponible + inscripciones[1]

    print(f"La cantidad de {cupon} es {cantidad_plan_disponible}")

def busqueda_precio(precio_minimo, precio_maximo, dic1, dic2):
    lista_planes = []

    for llave_inscripciones, precio_buscado in dic2.items():
        #print(llave_inscripciones)
        #print(precio_buscado)
        precio = precio_buscado[0]
        if precio > precio_minimo and precio < precio_maximo:
            for llave_planes, unidad in dic1.items():
                if llave_inscripciones == llave_planes:
                    lista_planes.append = [f"{unidad--llave_inscripciones}"]
                    break
    
    lista_planes.len() == 0
    print(unidad)
    lista_planes.sort()

def buscar_codigo(codigo, dic):
    pass

def validar_codigo(codigo_validar):
    if codigo_validar.strip() == "":
        return True

def validar_nombre(nombre_validar):
    if nombre_validar.len() == "":
        return True

def validar_tipo(tipo_validar):
    if tipo_validar == "mensual" and tipo_validar == "trimestral" and tipo_validar == 'anual':
        return True
    
def validar_duración(duracion_validar):
    try:
        duracion_validar == int(duracion_validar)
        return True
    except ValueError:
        return False

def validar_acceso_piscina(acceso_piscina_validar):
    if acceso_piscina_validar == "s":
        return True
    elif acceso_piscina_validar == "n":
        return False
    else:
        print("Favor indicar una opcion valida")

def validar_incluye_clases(incluye_clases_validar):
    if incluye_clases_validar == "s":
        return True
    elif incluye_clases_validar == "n":
        return False
    else:
        print("Favor indicar una opcion valida")
def validar_horario(horario_validar):
    if horario_validar == "":
        return True
    
def validar_precio(precio_validar):
    try:
        precio_validar == int(precio_validar)
        return True
    except ValueError:
        return False
def validar_cupos(cupos_validar):
    try:
        cupos_validar == int(cupos_validar)
        return True
    except ValueError:
        return False

def Agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
    pass

planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15],
}

while True:

    opcion_menu_validado = Leer_opcion()

    if opcion_menu_validado == 1: #.lower()

        tipo = input("Favor indicar un cupon para el plan: ")
        cupos_tipo(tipo, planes, inscripciones)

    elif opcion_menu_validado == 2:

        while True:
            try:
                p_min = int(input("Favor indicar un monto como rango minimo de precios: "))
                p_max = int(input("Favor indicar un monto como rango maximo de precios: "))
                if p_min > 0 or p_max < p_min:
                    print("Valores ingresados correctamente")
                    busqueda_precio(p_min, p_max, planes, inscripciones)
                else:
                   print("Estos valores deben ser mayores o iguales a cero y el precio minimo debe ser menor al mayor") 
            except ValueError:
                print("Debe ingresar valores enteros")
    elif opcion_menu_validado == 3:

        codigo_actualizar = input("Favor indicar codigo a actualizar: ")
        precio_actualizar = int(input("Favor indicar precio a actualizar: "))
        pass

    elif opcion_menu_validado == 4:
        codigo = input("Favor ingresar nuevo codigo: ")
        nombre = input("Favor ingresar nuevo nombre: ")
        tipo = input("Favor ingresar nuevo tipo: ")
        duración = int(input("Favor ingresar duracion como numero mayor que cero"))
        acceso_piscina = input("Favor indicar si tiene acceso a la piscina")
        incluye_clases = input("Favor indicar si incluye clases")
        horario = input("No vacío ni solo espacios en blanco")
        precio = int(input("Número entero mayor que cero"))
        cupos = int(input("Número entero mayor o igual a cero"))

        validar_codigo(codigo)
        validar_nombre(nombre)
        validar_tipo(tipo)
        validar_duración(duración)
        validar_acceso_piscina(acceso_piscina)
        validar_incluye_clases(incluye_clases)
        validar_horario(horario)
        validar_precio(precio)
        validar_cupos(cupos)

    elif opcion_menu_validado == 5:
        pass
    else:
        opcion_menu_validado == 6
        print("Programa finalizado.")
        break