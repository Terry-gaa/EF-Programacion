# Aqui se guarda y se lee la informacion del archivo de texto

import expedientes

# El archivo se crea en la misma carpeta del programa
RUTA = "expedientes.txt"


def guardar():
    # Guarda todos los expedientes, uno por linea, separados por |
    try:
        archivo = open(RUTA, "w", encoding="utf-8")
        for i in range(expedientes.total()):
            linea = (str(expedientes.correlativos[i]) + "|" +
                     expedientes.codigos[i] + "|" +
                     expedientes.dnis[i] + "|" +
                     expedientes.nombres[i] + "|" +
                     str(expedientes.grados[i]) + "|" +
                     expedientes.estados[i])
            archivo.write(linea + "\n")
        archivo.close()
    except OSError:
        print("[ERROR] No se pudo guardar el archivo.")


def cargar():
    # Lee el archivo y llena las listas (se usa cuando inicia el programa)
    try:
        archivo = open(RUTA, "r", encoding="utf-8")
    except FileNotFoundError:
        print("[INFO] Todavia no existe el archivo, se empieza vacio.")
        return
    except OSError:
        print("[ERROR] No se pudo abrir el archivo.")
        return

    cargados = 0
    try:
        for linea in archivo:
            linea = linea.strip()
            if linea == "" or expedientes.total() >= expedientes.MAXIMO:
                continue

            partes = linea.split("|")

            # Si la linea no tiene los 6 campos la ignoramos
            if len(partes) != 6:
                continue

            expedientes.correlativos.append(int(partes[0]))
            expedientes.codigos.append(partes[1])
            expedientes.dnis.append(partes[2])
            expedientes.nombres.append(partes[3])
            expedientes.grados.append(int(partes[4]))
            expedientes.estados.append(partes[5])
            cargados = cargados + 1

        print("[INFO] Se cargaron", cargados, "expedientes del archivo.")
    except ValueError:
        print("[ERROR] El archivo tiene datos danados, no se pudo leer completo.")
    finally:
        archivo.close()
