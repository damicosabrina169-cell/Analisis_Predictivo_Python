import pandas as pd


def limpiar_datos(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpia un DataFrame eliminando filas sin target, imputando nulos
    y convirtiendo la columna fecha a datetime.

    Pasos:
    1. Elimina filas con valores nulos en la columna 'target'.
    2. Imputa nulos en columnas numéricas con la mediana de cada columna.
    3. Imputa nulos en columnas categóricas con la moda de cada columna.
    4. Convierte la columna 'fecha' al tipo datetime.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame de entrada con posibles valores nulos y fechas en texto.

    Returns
    -------
    pd.DataFrame
        Copia del DataFrame limpio y listo para análisis.
    """
    # Trabajar sobre una copia para no modificar el DataFrame original
    df_limpio = df.copy()

    # Eliminar filas donde la columna target tenga valores nulos
    df_limpio = df_limpio.dropna(subset=["target"])

    # Identificar columnas numéricas (excluyendo target, que ya no tiene nulos)
    columnas_numericas = df_limpio.select_dtypes(include="number").columns.tolist()
    columnas_numericas = [
        col for col in columnas_numericas if col != "target"
    ]

    # Imputar nulos en columnas numéricas con la mediana de cada una
    for col in columnas_numericas:
        mediana = df_limpio[col].median()
        df_limpio[col] = df_limpio[col].fillna(mediana)

    # Identificar columnas categóricas (texto y category)
    columnas_categoricas = df_limpio.select_dtypes(
        include=["str", "object", "category"]
    ).columns.tolist()
    # Excluir 'fecha', que se convierte por separado
    columnas_categoricas = [
        col for col in columnas_categoricas if col != "fecha"
    ]

    # Imputar nulos en columnas categóricas con la moda de cada una
    for col in columnas_categoricas:
        moda = df_limpio[col].mode(dropna=True)
        if not moda.empty:
            df_limpio[col] = df_limpio[col].fillna(moda.iloc[0])

    # Convertir la columna fecha de texto a datetime
    df_limpio["fecha"] = pd.to_datetime(df_limpio["fecha"])

    return df_limpio


if __name__ == "__main__":
    # Conjunto de datos de prueba con nulos y fechas en formato texto
    datos_prueba = pd.DataFrame(
        {
            "target": [1, 0, None, 1, 0, 1, None],
            "edad": [25, 30, None, 45, 28, None, 35],
            "ingresos": [50000, None, 60000, 75000, 40000, 55000, None],
            "categoria": ["A", "B", None, "A", None, "C", "B"],
            "ciudad": ["Buenos Aires", None, "Córdoba", "Rosario", "Mendoza", None, "La Plata"],
            "fecha": [
                "2024-01-15",
                "2024-02-20",
                "2024-03-10",
                None,
                "2024-05-01",
                "2024-06-18",
                "2024-07-22",
            ],
        }
    )

    print("=== DataFrame ANTES de la limpieza ===")
    print(datos_prueba)
    print(f"\nTipos de datos:\n{datos_prueba.dtypes}")
    print(f"\nValores nulos por columna:\n{datos_prueba.isnull().sum()}")

    df_limpio = limpiar_datos(datos_prueba)

    print("\n=== DataFrame DESPUÉS de la limpieza ===")
    print(df_limpio)
    print(f"\nTipos de datos:\n{df_limpio.dtypes}")
    print(f"\nValores nulos por columna:\n{df_limpio.isnull().sum()}")
