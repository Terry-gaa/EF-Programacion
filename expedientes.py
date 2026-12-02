# Aqui estan los arreglos paralelos y las funciones principales
# (registrar, buscar, ordenar y mostrar)

import validaciones
import archivos

MAXIMO = 100

# Arreglos paralelos (listas): la misma posicion es el mismo expediente
correlativos = []
codigos = []
dnis = []
nombres = []
grados = []
estados = []


def total():
    # Cantidad de expedientes guardados
    return len(codigos)


def formatear_correlativo(n):
    # Convierte 1 en "0001"
    return str(n).zfill(4)


def buscar_secuencial(claves, buscado):
    # Busqueda secuencial: devuelve la posicion o -1 si no lo encuentra
    for i in range(len(claves)):
        if claves[i] == buscado:
            return i
    return -1


def insertar(dni, nombre, grado):
    # Agrega un expediente nuevo al final de las listas
    numero = total() + 1
    correlativos.append(numero)
    codigos.append("EXP-2026-" + formatear_correlativo(numero))
    dnis.append(dni)
    nombres.append(nombre)
    grados.append(grado)
    estados.append("RECIBIDO")


def registrar():
    # Pide los datos al usuario, los valida y registra el expediente
    print()
    print(">>> REGISTRO DE NUEVA SOLICITUD DE MATRICULA <<<")

    if total() >= MAXIMO:
        print("[ERROR] Ya no hay espacio (maximo", MAXIMO, "expedientes).")
        return

    # 1. DNI (se repite hasta que sea valido o escriba 0 para cancelar)
    dni_ok = False
    while not dni_ok:
        print("Ingrese el DNI del estudiante (8 digitos, 0 = cancelar): ", end="")
        dni = validaciones.leer_texto()

        if dni == "0":
            print("Registro cancelado.")
            return

        dni_ok = validaciones.es_dni_valido(dni)
        if not dni_ok:
            print("[ERROR] DNI invalido. Debe tener exactamente 8 numeros.")

    # 2. Revisar que el DNI no este repetido
    if buscar_secuencial(dnis, dni) != -1:
        print("[AVISO] Este DNI ya tiene un expediente registrado.")
        return

    # 3. Nombre (minimo 5 caracteres, lo pasamos a mayusculas)
    nombre_ok = False
    while not nombre_ok:
        print("Ingrese nombres y apellidos completos: ", end="")
        nombre = validaciones.leer_texto().upper()
        nombre = nombre.replace("|", " ")  # el | lo usamos para separar en el archivo

        nombre_ok = validaciones.es_nombre_valido(nombre)
        if not nombre_ok:
            print("[ERROR] El nombre debe tener al menos 5 caracteres.")

    # 4. Grado (1 a 5)
    grado = 0
    while grado == 0:
        print("Ingrese el grado al que postula (1 al 5 de secundaria): ", end="")
        grado = validaciones.convertir_en_rango(validaciones.leer_texto(), 1, 5)

        if grado == 0:
            print("[ERROR] Ingrese un numero entero entre 1 y 5.")

    # 5. Guardar en las listas y en el archivo
    insertar(dni, nombre, grado)
    archivos.guardar()

    pos = total() - 1
    print()
    print("[REGISTRO EXITOSO]")
    print("Codigo asignado :", codigos[pos])
    print("Estudiante      :", nombres[pos])
    print("Estado          :", estados[pos])


def consultar(modo):
    # modo 1 = buscar por codigo, modo 2 = buscar por DNI
    print()

    if total() == 0:
        print("[INFO] No hay registros en el sistema.")
        return

    if modo == 1:
        print(">>> CONSULTA POR CODIGO <<<")
        print("Ingrese el codigo (ejemplo EXP-2026-0001): ", end="")
        clave = validaciones.leer_texto().upper()
        pos = buscar_secuencial(codigos, clave)
    else:
        print(">>> CONSULTA POR DNI <<<")
        print("Ingrese el DNI del estudiante: ", end="")
        clave = validaciones.leer_texto()
        pos = buscar_secuencial(dnis, clave)

    if pos != -1:
        print()
        print("=== EXPEDIENTE ENCONTRADO ===")
        print("Codigo de seguimiento :", codigos[pos])
        print("DNI del alumno        :", dnis[pos])
        print("Apellidos y nombres   :", nombres[pos])
        print("Grado de estudio      :", grados[pos], "de secundaria")
        print("Estado actual         :", estados[pos])
        print("=============================")
    else:
        print("[NO ENCONTRADO] No existe un expediente con:", clave)


def intercambiar(a, b):
    # Cambia de lugar dos posiciones en los 6 arreglos a la vez
    correlativos[a], correlativos[b] = correlativos[b], correlativos[a]
    codigos[a], codigos[b] = codigos[b], codigos[a]
    dnis[a], dnis[b] = dnis[b], dnis[a]
    nombres[a], nombres[b] = nombres[b], nombres[a]
    grados[a], grados[b] = grados[b], grados[a]
    estados[a], estados[b] = estados[b], estados[a]


def ordenar_por_codigo(ascendente):
    # Ordenamiento burbuja usando el correlativo como clave
    n = total()
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if ascendente:
                desordenado = correlativos[j] > correlativos[j + 1]
            else:
                desordenado = correlativos[j] < correlativos[j + 1]

            if desordenado:
                intercambiar(j, j + 1)


def mostrar_tabla():
    # Muestra la tabla con todos los expedientes
    print("CODIGO".ljust(15) + "| " + "DNI".ljust(10) + "| " +
          "ESTUDIANTE".ljust(30) + "| " + "GRADO".ljust(9) + "| ESTADO")
    print("-" * 80)

    for i in range(total()):
        grado_texto = str(grados[i]) + " Sec."
        print(codigos[i].ljust(15) + "| " + dnis[i].ljust(10) + "| " +
              nombres[i].ljust(30) + "| " + grado_texto.ljust(9) + "| " + estados[i])

    print("-" * 80)
    print("Total de expedientes:", total())


def listar_ordenado():
    # Pregunta el orden, ordena y muestra el reporte
    print()
    print(">>> REPORTE DE EXPEDIENTES ORDENADOS POR CODIGO <<<")

    if total() == 0:
        print("[INFO] No hay expedientes para mostrar.")
        return

    print("Orden: 1 = ascendente (menor a mayor), 2 = descendente (mayor a menor)")
    print("Seleccione (1-2): ", end="")
    sentido = validaciones.convertir_en_rango(validaciones.leer_texto(), 1, 2)

    if sentido == 0:
        print("[ERROR] Opcion de orden no valida.")
        return

    ordenar_por_codigo(sentido == 1)
    print()
    mostrar_tabla()


def cargar_datos_demo():
    # Carga 3 expedientes ficticios para probar
    print()

    if buscar_secuencial(dnis, "73948201") != -1:
        print("[INFO] Los datos de prueba ya fueron cargados.")
        return

    if total() + 3 > MAXIMO:
        print("[ERROR] No hay espacio para los datos de prueba.")
        return

    insertar("73948201", "CARLOS RAMOS QUISPE", 3)
    insertar("70000002", "ANA TORRES DIAZ", 1)
    insertar("70000003", "LUIS MENDOZA PAZ", 5)
    archivos.guardar()
    print("[OK] Se cargaron 3 expedientes de prueba.")
