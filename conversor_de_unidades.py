"""
Nombre: Conversor de unidades
Propósito: Programa que convierte diferentes escalas de temperatura.
Autor: Victor Santiago Diaz Vega
Fecha de creación: 21/04/2024
"""


import os


def detener_ejecucion():
    """Realiza una pausa en la pantalla hasta que el usuario presione Enter."""
    input("\nPresione <ENTER> para continuar...")


def capturar_temperatura():
    """
    Solicita al usuario una temperatura y la valida.
    Returns:
        float: El valor de la temperatura ingresada o 0.0 si hay error.
    """
    try:
        valor = input("Por favor digite la temperatura a convertir: ")
        return float(valor)
    except ValueError:
        print("Error: Debe ingresar un número válido.")
        return 0.0


def celsius_a_fahrenheit(c):
    """Convierte grados Celsius a Fahrenheit."""
    return (c * 9 / 5) + 32


def celsius_a_kelvin(c):
    """Convierte grados Celsius a Kelvin."""
    return c + 273.15


def kelvin_a_fahrenheit(k):
    """Convierte grados Kelvin a Fahrenheit."""
    return (k - 273.15) * 9 / 5 + 32


def kelvin_a_celsius(k):
    """Convierte grados Kelvin a Celsius."""
    return k - 273.15


def fahrenheit_a_kelvin(f):
    """Convierte grados Fahrenheit a Kelvin."""
    return (f - 32) * 5 / 9 + 273.15


def fahrenheit_a_celsius(f):
    """Convierte grados Fahrenheit a Celsius."""
    return (f - 32) * 5 / 9


def mostrar_menu():
    """Imprime las opciones disponibles en la consola."""
    print("\n" + "=" * 30)
    print("  SISTEMA DE CONVERSIÓN SENA")
    print("=" * 30)
    print("1 -> Capturar Temperatura")
    print("2 -> Celsius a Fahrenheit")
    print("3 -> Celsius a Kelvin")
    print("4 -> Kelvin a Fahrenheit")
    print("5 -> Kelvin a Celsius")
    print("6 -> Fahrenheit a Kelvin")
    print("7 -> Fahrenheit a Celsius")
    print("0 -> Salir")


def main():
    """Función principal que controla el flujo del programa."""
    temperatura = 0.0
    ejecutando = True

    while ejecutando:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            temperatura = capturar_temperatura()
            print(f"Temperatura actual guardada: {temperatura}")
        elif opcion == '2':
            resultado = celsius_a_fahrenheit(temperatura)
            print(f"{temperatura}°C equivale a {resultado:.2f}°F")
            detener_ejecucion()
        elif opcion == '3':
            resultado = celsius_a_kelvin(temperatura)
            print(f"{temperatura}°C equivale a {resultado:.2f} K")
            detener_ejecucion()
        elif opcion == '4':
            resultado = kelvin_a_fahrenheit(temperatura)
            print(f"{temperatura} K equivale a {resultado:.2f}°F")
            detener_ejecucion()
        elif opcion == '5':
            resultado = kelvin_a_celsius(temperatura)
            print(f"{temperatura} K equivale a {resultado:.2f}°C")
            detener_ejecucion()
        elif opcion == '6':
            resultado = fahrenheit_a_kelvin(temperatura)
            print(f"{temperatura}°F equivale a {resultado:.2f} K")
            detener_ejecucion()
        elif opcion == '7':
            resultado = fahrenheit_a_celsius(temperatura)
            print(f"{temperatura}°F equivale a {resultado:.2f}°C")
            detener_ejecucion()
        elif opcion == '0':
            print("Saliendo del sistema... ¡Hasta luego!")
            ejecutando = False
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    main()