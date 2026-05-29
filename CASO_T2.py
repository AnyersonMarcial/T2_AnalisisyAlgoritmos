import random as rd


def crear_matriz(n):
    matriz = []
    for i in range(n):
        fila = []
        for j in range(n):
            fila.append(rd.randint(99, 999))
        matriz.append(fila)
    return matriz


def mostrar_matriz_cuadrada(matriz):
    n = len(matriz)
    for i in range(n):
        for j in range(n):
            print(f"{matriz[i][j]:4d}", end="")
        print()


def contar_multiplos(matriz, ini_fila, fin_fila, ini_col, fin_col):
    if ini_fila > fin_fila or ini_col > fin_col:
        return 0

    if ini_fila == fin_fila and ini_col == fin_col:
        num = matriz[ini_fila][ini_col]
        return 1 if (num % 5 == 0 or num % 7 == 0) else 0

    mid_fila = (ini_fila + fin_fila) // 2
    mid_col = (ini_col + fin_col) // 2

    c1 = contar_multiplos(matriz, ini_fila, mid_fila, ini_col, mid_col)
    c2 = contar_multiplos(matriz, ini_fila, mid_fila, mid_col + 1, fin_col)
    c3 = contar_multiplos(matriz, mid_fila + 1, fin_fila, ini_col, mid_col)
    c4 = contar_multiplos(matriz, mid_fila + 1, fin_fila, mid_col + 1, fin_col)

    return c1 + c2 + c3 + c4


def main():
    while True:
        try:
            n = int(input("Ingrese el tamano de la matriz cuadrada (N x N): "))
            if n > 0:
                break
            print("Debe ingresar un entero positivo.")
        except ValueError:
            print("Entrada invalida. Ingrese un numero entero.")

    matriz = crear_matriz(n)
    print(f"\nMatriz generada de {n} x {n} con numeros aleatorios (99-999):\n")
    mostrar_matriz_cuadrada(matriz)

    resultado = contar_multiplos(matriz, 0, n - 1, 0, n - 1)
    print(f"\nCantidad de numeros multiplos de 5 o 7: {resultado}")


if __name__ == "__main__":
    main()
