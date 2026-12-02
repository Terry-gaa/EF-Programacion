# MESA DE PARTES DIGITAL - I.E.P Santo Domingo
# Fundamentos de Programacion (CIIN1205P) - Evaluacion Final
# Para ejecutar: python main.py

import validaciones
import expedientes
import archivos


def mostrar_menu():
    print()
    print("==================================================================")
    print("   MESA DE PARTES DIGITAL - I.E.P Santo Domingo")
    print("==================================================================")
    print("1. Registrar nueva solicitud de matricula")
    print("2. Consultar expediente por CODIGO")
    print("3. Consultar expediente por DNI")
    print("4. Listar expedientes ordenados por codigo")
    print("5. Cargar datos de prueba (solo demostracion)")
    print("6. Salir del sistema")
    print("------------------------------------------------------------------")
    print("Seleccione una opcion (1-6): ", end="")


def main():
    # Al empezar, leemos lo que se guardo en el archivo la ultima vez
    archivos.cargar()

    opcion = 0
    while opcion != 6:
        mostrar_menu()
        opcion = validaciones.convertir_en_rango(validaciones.leer_texto(), 1, 6)

        if opcion == 1:
            expedientes.registrar()
        elif opcion == 2:
            expedientes.consultar(1)
        elif opcion == 3:
            expedientes.consultar(2)
        elif opcion == 4:
            expedientes.listar_ordenado()
        elif opcion == 5:
            expedientes.cargar_datos_demo()
        elif opcion == 6:
            print()
            print("Cerrando sesion de mesa de partes...")
        else:
            print()
            print("[ERROR] Opcion no valida. Ingrese un numero del 1 al 6.")

        if opcion != 6:
            print()
            print("Presione Enter para continuar...", end="")
            validaciones.leer_texto()


main()
