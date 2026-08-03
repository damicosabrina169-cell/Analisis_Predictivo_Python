import math


def _validar_entero(n) -> None:
    """
    Comprueba que la entrada sea un entero válido antes de evaluar primalidad.

    Centralizar la validación facilita mantener un único criterio de entrada
    y evita repetir la misma lógica si la función crece en el futuro.
    """
    if not isinstance(n, int):
        raise ValueError("El argumento debe ser un número entero.")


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

    Notes
    -----
    Casos borde contemplados:
    - Enteros menores que 2 (0, 1, negativos) retornan False.
    - El valor 2 retorna True (único primo par).
    - Los pares mayores que 2 retornan False sin evaluar más divisores.
    - En Python, bool hereda de int; es_primo(True) equivale a es_primo(1).
    """
    _validar_entero(n)

    # --- Salidas tempranas: casos resueltos sin recorrer divisores ---
    if n < 2:
        return False

    if n == 2:
        return True

    # Todo par > 2 tiene divisor 2; se descarta antes del bucle principal
    if n % 2 == 0:
        return False

    # --- Búsqueda de divisores impares hasta √n ---
    # Si n = a × b con a ≤ b, entonces a ≤ √n. Basta comprobar hasta ahí.
    limite = math.isqrt(n)

    for divisor in range(3, limite + 1, 2):
        if n % divisor == 0:
            return False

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
