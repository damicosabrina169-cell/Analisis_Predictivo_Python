def calcular_factorial(n: int) -> int:
    """
    Calcula el factorial de un número entero no negativo.

    El factorial de n (n!) es el producto de todos los enteros
    positivos desde 1 hasta n. Por definición, 0! = 1.

    Parameters
    ----------
    n : int
        Número entero no negativo del cual se calcula el factorial.

    Returns
    -------
    int
        Resultado de n! (n factorial).

    Raises
    ------
    ValueError
        Si n es negativo o no es un número entero.
    """
    # Validar que el argumento sea un entero
    if not isinstance(n, int):
        raise ValueError("El argumento debe ser un número entero.")

    # Validar que el número no sea negativo
    if n < 0:
        raise ValueError("El número no puede ser negativo.")

    # Caso base: 0! = 1
    if n == 0:
        return 1

    # Multiplicar sucesivamente desde 1 hasta n
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i

    return resultado


if __name__ == "__main__":
    # Ejemplo 1: factorial de 0 (caso base)
    print(f"0! = {calcular_factorial(0)}")

    # Ejemplo 2: factorial de 5
    print(f"5! = {calcular_factorial(5)}")

    # Ejemplo 3: factorial de 7
    print(f"7! = {calcular_factorial(7)}")

    # Ejemplo 4: validación con número negativo
    try:
        calcular_factorial(-3)
    except ValueError as e:
        print(f"Error con -3: {e}")

    # Ejemplo 5: validación con un valor que no es entero
    try:
        calcular_factorial(4.5)
    except ValueError as e:
        print(f"Error con 4.5: {e}")
