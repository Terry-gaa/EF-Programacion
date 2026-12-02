# Aqui estan las funciones que revisan los datos que escribe el usuario


def es_dni_valido(dni):
    # El DNI debe tener 8 caracteres y todos deben ser numeros
    if len(dni) != 8:
        return False

    for caracter in dni:
        if caracter < "0" or caracter > "9":
            return False
    return True


def es_nombre_valido(nombre):
    # El nombre debe tener minimo 5 caracteres (sin contar espacios de los lados)
    return len(nombre.strip()) >= 5


def convertir_en_rango(texto, minimo, maximo):
    # Convierte el texto a numero. Si no es numero o esta fuera del rango devuelve 0
    if texto.isdigit():
        numero = int(texto)
        if numero >= minimo and numero <= maximo:
            return numero
    return 0


def leer_texto():
    # Lee una linea del teclado. Si ya no hay mas datos devuelve texto vacio
    try:
        return input().strip()
    except EOFError:
        return ""
