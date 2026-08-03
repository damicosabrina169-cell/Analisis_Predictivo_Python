import math


def es_primo(n: int) -> bool:
    """
    Determina si un número entero es primo.

    Un número primo es aquel mayor que 1 que solo es divisible
    por 1 y por sí mismo.

    Parameters
    ----------
    n : int
        Número entero a evaluar.

    Returns
    -------
    bool
        True si n es primo, False en caso contrario.

    Raises
    ------
    ValueError
        Si n no es un número entero.
    """
    # Validar que el argumento sea un entero
    if not isinstance(n, int):
        raise ValueError("El argumento debe ser un número entero.")

    # Por definición, los primos son enteros positivos mayores que 1
    if n < 2:
        return False

    # Caso trivial: 2 es el único número par que cumple la definición de primo
    if n == 2:
        return True

    # Optimización: todo par mayor que 2 tiene al menos el divisor 2,
    # por lo que puede descartarse sin entrar al bucle principal
    if n % 2 == 0:
        return False

    # Solo hace falta probar divisores hasta √n: si n = a × b y a ≤ b,
    # entonces a ≤ √n. Si ningún entero hasta √n divide a n, tampoco
    # existirá un divisor mayor (sería su par complementario).
    limite = math.isqrt(n)

    # Recorrer únicamente candidatos impares (3, 5, 7, …).
    # Ya descartamos los pares; esto reduce a la mitad las iteraciones.
    for divisor in range(3, limite + 1, 2):
        if n % divisor == 0:
            # Encontrado un divisor distinto de 1 y n → no es primo
            return False

    # Ningún divisor en el rango probado: n es primo
    return True


if __name__ == "__main__":
    # Ejemplo 1: número primo
    print(f"¿7 es primo? {es_primo(7)}")

    # Ejemplo 2: número compuesto (no primo)
    print(f"¿10 es primo? {es_primo(10)}")

    # Ejemplo 3: 1 no es primo
    print(f"¿1 es primo? {es_primo(1)}")

    # Ejemplo 4: el primer primo
    print(f"¿2 es primo? {es_primo(2)}")

    # Ejemplo 5: validación con un valor que no es entero
    try:
        es_primo(4.5)
    except ValueError as e:
        print(f"Error con 4.5: {e}")
