# ==============================
# CALCULADORA DE CONJUNTOS EN CONSOLA
# ==============================

# Función para leer un conjunto desde consola
def leer_conjunto(nombre):
    """
    Pide al usuario que ingrese los elementos de un conjunto separados por comas
    y devuelve un conjunto de Python (tipo set).
    """
    entrada = input(f"Ingrese los elementos al conjunto {nombre}, separados por comas: ")
    # Divido la cadena por comas y elimino espacios extra
    elementos = [x.strip() for x in entrada.split(",")]
    # Creo un conjunto eliminando duplicados automáticamente
    return set(elementos)

# Funciones para las operaciones entre conjuntos
def union(a, b):
    return a | b  # Operador | hace la unión en Python

def interseccion(a, b):
    return a & b  # Operador & hace la intersección

def diferencia(a, b):
    return a - b  # Elementos en A que no están en B

def diferencia_simetrica(a, b):
    return a ^ b  # Elementos que están en A o en B, pero no en ambos

# Función para mostrar el menú y leer la opción del usuario
def mostrar_menu():
    print("\n=== CALCULADORA DE CONJUNTOS ===")
    print("1) Unión")
    print("2) Intersección")
    print("3) Diferencia (A - B)")
    print("4) Diferencia")
    print("5) Diferencia Simétrica")
    print("q) Salir")
    return input("Elige una opción: ").strip().lower()

# Bloque principal del programa
if __name__ == "__main__":
    while True:  # Bucle infinito hasta que el usuario decida salir
        opcion = mostrar_menu()

        if opcion == "q":  # Si elige salir
            print("¡Hasta luego!")
            break  # Rompe el bucle y termina el programa

        elif opcion in ("1", "2", "3", "4"):  # Si es una opción válida
            # Leer los conjuntos A y B desde la entrada del usuario
            A = leer_conjunto("A")
            B = leer_conjunto("B")

            # Ejecutar la operación elegida
            if opcion == "1":
                resultado = union(A, B)
                operacion = "Unión"
            elif opcion == "2":
                resultado = interseccion(A, B)
                operacion = "Intersección"
            elif opcion == "3":
                resultado = diferencia(A, B)
                operacion = "Diferencia (A - B)"
            else:  # opción == "4"
                resultado = diferencia_simetrica(A, B)
                operacion = "Diferencia Simétrica"

            # Mostrar el resultado
            print(f"\nResultado de {operacion}: {resultado}\n")

        else:  # Si la opción no es válida
            print("Opción no válida. Intenta de nuevo.")
