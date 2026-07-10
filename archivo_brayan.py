planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15]
}
 
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))

            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
def cupos_tipo(tipo, planes, inscripciones):
    total = 0
    for codigo, datos in planes.items():
        if datos[1].lower() == tipo.lower():
            total += inscripciones.get(codigo, [0, 0])[1]
            print(f"El total de cupos disponibles es: {total}")
def busqueda_precio(p_min, p_max, planes, inscripciones):
        resultados = []
        for codigo, datos in inscripciones.items():
            precio, cupos = datos
            if p_min <= precio <= p_max and cupos != 0:
                nombre = planes[codigo][0]
                resultados.append(f"{nombre}--{codigo}")
                if resultados:
                    print("Los planes encontrados son:", sorted(resultados))
                else:
                    print("No hay planes en ese rango de precios.")
def buscar_codigo(codigo, diccionario):
    codigo = codigo.upper()
    return codigo in (key.upper() for key in diccionario.keys())
def actualizar_precio(codigo, nuevo_precio, inscripciones):
    for key in inscripciones.keys():
        if key.upper() == codigo.upper():
            inscripciones[key][0] = nuevo_precio
        return True
    return False
def validar_codigo(codigo, planes, inscripciones):
    return codigo.strip() != '' and not buscar_codigo(codigo, planes) and not buscar_codigo(codigo, inscripciones)
def validar_nombre(nombre):
    return nombre.strip() != ''
def validar_tipo(tipo):
    return tipo in ['mensual', 'trimestral', 'anual']
def validar_duracion(duracion):
    return isinstance(duracion, int) and duracion > 0
def validar_sn(valor):
    return valor in ['s', 'n']
def validar_horario(horario):
    return horario.strip() != ''
def validar_precio(precio):
    return isinstance(precio, int) and precio > 0
def validar_cupos(cupos):
    return isinstance(cupos, int) and cupos >= 0
def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones):
    if buscar_codigo(codigo, planes) or buscar_codigo(codigo, inscripciones):
        return False    
    planes[codigo] = [nombre, tipo, duracion, acceso_piscina, incluye_clases, horario]
    inscripciones[codigo] = [precio, cupos]
    return True
def eliminar_plan(codigo, planes, inscripciones):
    for key in list(planes.keys()):
        if key.upper() == codigo.upper():
            del planes[key]
            del inscripciones[key]
            return True
        return False
while True:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("====================================")
    opcion = leer_opcion()
    if opcion == 1:
        tipo = input("Ingrese tipo de plan a consultar: ")
        cupos_tipo(tipo, planes, inscripciones)
    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min >= 0 and p_max >= p_min:
                    break
                else:
                    print("Debe ingresar valores enteros")
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(p_min, p_max, planes, inscripciones)
    elif opcion == 3:
        while True:
            codigo = input("Ingrese código del plan: ")
            try:
                nuevo_precio = int(input("Ingrese nuevo precio: "))
                if nuevo_precio > 0:
                    actualizado = actualizar_precio(codigo, nuevo_precio, inscripciones)
                    if actualizado:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("Debe ingresar un precio válido")
            except ValueError:
                print("Debe ingresar un precio válido")
                seguir = input("¿Desea actualizar otro precio (s/n)?: ")
                if seguir.lower() != 's':
                    break
    elif opcion == 4:
        codigo = input("Ingrese código del plan: ")
        nombre = input("Ingrese nombre del plan: ")
        tipo = input("Ingrese tipo (mensual/trimestral/anual): ")
        try:
            duracion = int(input("Ingrese duración (meses): "))
        except ValueError:
            duracion = -1
        acceso_piscina = input("¿Incluye acceso a piscina? (s/n): ")
        incluye_clases = input("¿Incluye clases grupales? (s/n): ")
        horario = input("Ingrese horario: ")
        try:
                precio = int(input("Ingrese precio: "))
        except ValueError:
                precio = -1
        try:
            cupos = int(input("Ingrese cupos: "))
        except ValueError:
            cupos = -1
            if not validar_codigo(codigo, planes, inscripciones):
                        print("Código inválido o ya existe")
            elif not validar_nombre(nombre):
                        print("Nombre inválido")
            elif not validar_tipo(tipo):
                        print("Tipo inválido")
            elif not validar_duracion(duracion):
                        print("Duración inválida")
            elif not validar_sn(acceso_piscina):
                        print("Valor de acceso a piscina inválido")
            elif not validar_sn(incluye_clases):
                        print("Valor de clases grupales inválido")
            elif not validar_horario(horario):
                        print("Horario inválido")
            elif not validar_precio(precio):
                        print("Precio inválido")
            elif not validar_cupos(cupos):
                        print("Cupos inválidos")
            else:
                acceso_piscina_bool = True if acceso_piscina == 's' else False
                incluye_clases_bool = True if incluye_clases == 's' else False
            agregado = agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina_bool, incluye_clases_bool, horario, precio, cupos, planes, inscripciones)
            if agregado:
                    print("Plan agregado")
            else:
                print("El código ya existe")

    elif opcion == 5:
        codigo = input("Ingrese código del plan a eliminar: ")
        eliminado = eliminar_plan(codigo, planes, inscripciones)
        if eliminado:
            print("Plan eliminado")
        else:
            print("El código no existe")
    elif opcion == 6:
        print("Programa finalizado.")
    break