# Fase 5 - Evaluacion Final POA
# Fundamentos de Programacion (213022) - Grupo 62
# Problema 1: nivel de compromiso de las sesiones de clientes
# Autor: Julio Cesar Fonseca Fonseca

DURACION_ALTA = 180   # segundos
CLICS_ALTOS = 8
DURACION_BAJA = 60    # segundos
CLICS_BAJOS = 3

# Matriz: [ID del cliente, Duracion de la sesion (segundos), Numero de clics]
sesiones = [
    [101, 240, 12],
    [102, 45, 10],
    [103, 120, 5],
    [104, 200, 2],
    [105, 180, 9],
    [106, 300, 8],
    [107, 60, 3],
]


def clasificar_compromiso(duracion, clics):
    """Devuelve Alto, Bajo o Medio segun la duracion y los clics de una sesion."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    if duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    return "Medio"


def matriz_valida(matriz):
    """Verifica que cada fila tenga tres numeros no negativos."""
    if len(matriz) < 5:
        return False
    for fila in matriz:
        if len(fila) != 3:
            return False
        for dato in fila:
            if not isinstance(dato, (int, float)) or dato < 0:
                return False
    return True


def mostrar_informe(matriz):
    print("=" * 40)
    print("INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID cliente':<12}{'Compromiso':>12}")
    print("-" * 40)
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}
    for fila in matriz:
        nivel = clasificar_compromiso(fila[1], fila[2])
        print(f"{fila[0]:<12}{nivel:>12}")
        conteo[nivel] += 1
    print("-" * 40)
    print(f"Alto: {conteo['Alto']}  Medio: {conteo['Medio']}  Bajo: {conteo['Bajo']}")


def pedir_numero(mensaje, minimo, maximo):
    """Pide un numero entero entre minimo y maximo, y repite hasta que sea valido."""
    while True:
        texto = input(mensaje).strip()
        if not texto.isdigit():
            print("  Escriba un numero entero valido.")
            continue
        valor = int(texto)
        if valor < minimo or valor > maximo:
            print(f"  El valor debe estar entre {minimo} y {maximo}.")
            continue
        return valor


def agregar_sesion(matriz):
    identificador = pedir_numero("  ID del cliente: ", 1, 999999)
    duracion = pedir_numero("  Duracion en segundos: ", 0, 86400)
    clics = pedir_numero("  Numero de clics: ", 0, 100000)
    matriz.append([identificador, duracion, clics])
    print("  Sesion agregada.")


def menu():
    opcion = ""
    while opcion != "3":
        print()
        print("1. Mostrar informe")
        print("2. Agregar una sesion")
        print("3. Salir")
        opcion = input("Elija una opcion: ").strip()
        if opcion == "1":
            mostrar_informe(sesiones)
        elif opcion == "2":
            agregar_sesion(sesiones)
        elif opcion == "3":
            print("Fin del programa.")
        else:
            print("Opcion no valida.")


def main():
    if not matriz_valida(sesiones):
        print("La matriz de datos no es valida.")
        return
    mostrar_informe(sesiones)
    menu()


if __name__ == "__main__":
    main()
