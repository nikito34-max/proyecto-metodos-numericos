
# =====================================================
# PROYECTO A - NAVEGACION INERCIAL
# Escuela Politecnica Nacional
# Asignatura: Metodos Numericos
#
# Desarrollo: Nikolai Ortega y Adrian Cedeno
#
# Objetivo:
# Estimar velocidad y desplazamiento utilizando
# los metodos de Euler y trapecios.
#
# Estado: pendiente de validacion experimental.
# =====================================================

import numpy as np
import pandas as pd
import argparse
import json

from pathlib import Path
from calibracion import aplicar_calibracion


# =====================================================
# METODO DE EULER
# =====================================================

def metodo_euler(tiempo, valores, inicial=0.0):

    resultado = np.zeros(len(tiempo))

    resultado[0] = inicial

    for i in range(1, len(tiempo)):

        dt = tiempo[i] - tiempo[i - 1]

        resultado[i] = (

            resultado[i - 1]
            + valores[i - 1] * dt

        )

    return resultado


# =====================================================
# METODO DE TRAPECIOS
# =====================================================

def metodo_trapecios(tiempo, valores, inicial=0.0):

    resultado = np.zeros(len(tiempo))

    resultado[0] = inicial

    for i in range(1, len(tiempo)):

        dt = tiempo[i] - tiempo[i - 1]

        resultado[i] = (

            resultado[i - 1]

            + (
                valores[i - 1] + valores[i]
            ) * dt / 2

        )

    return resultado


# =====================================================
# ALTURA BAROMETRICA RELATIVA
# =====================================================

def altura_barometrica(presion, presion_ref):

    if presion_ref <= 0:

        raise ValueError(
            "La presion de referencia debe ser positiva."
        )

    presion = np.asarray(presion, dtype=float)

    presion = np.where(
        presion > 0,
        presion,
        np.nan
    )

    return 44330 * (

        1 - (presion / presion_ref) ** (1 / 5.255)

    )


# =====================================================
# ANALISIS DE ERRORES
# =====================================================

def calcular_error(estimado, referencia):

    error_absoluto = abs(
        estimado - referencia
    )

    if referencia != 0:

        error_relativo = (

            error_absoluto / abs(referencia)

        ) * 100

    else:

        error_relativo = None

    return {

        "valor_estimado_m": float(estimado),

        "valor_real_m": float(referencia),

        "error_absoluto_m": float(error_absoluto),

        "error_relativo_porcentaje": (
            float(error_relativo)
            if error_relativo is not None
            else None
        )

    }


# =====================================================
# PROCESAMIENTO DE MEDICIONES
# =====================================================

def procesar_datos(
    ruta,
    eje,
    salida,
    calibracion=None,
    altura_real=None,
    reposo_inicial=5.0,
    sentido=1
):

    datos = pd.read_csv(ruta)

    datos = datos.reset_index(drop=True)

    if len(datos) < 2:

        raise ValueError(
            "No hay suficientes mediciones."
        )

    tiempo = datos["tiempo_us"].to_numpy(
        dtype=float
    )

    # Conversion de microsegundos a segundos.
    tiempo = (tiempo - tiempo[0]) / 1e6

    dt = np.diff(tiempo)

    if not np.all(np.isfinite(tiempo)):

        raise ValueError(
            "Existen marcas temporales invalidas."
        )

    if np.any(dt <= 0):

        raise ValueError(
            "Las marcas temporales no son crecientes."
        )

    if reposo_inicial <= 0:

        raise ValueError(
            "El tiempo de reposo debe ser positivo."
        )

    if tiempo[-1] <= reposo_inicial:

        raise ValueError(
            "La captura debe superar el reposo inicial."
        )

    frecuencia_real = (

        (len(tiempo) - 1) / tiempo[-1]

    )

    # Aplicar la calibracion si esta disponible.
    if calibracion:

        with open(
            calibracion,
            "r",
            encoding="utf-8"
        ) as archivo:

            coeficientes = json.load(archivo)

        datos = aplicar_calibracion(
            datos,
            coeficientes
        )

        columna = f"a{eje}_cal"

    else:

        columna = f"a{eje}"

    aceleracion = datos[columna].to_numpy(
        dtype=float
    )

    if not np.all(np.isfinite(aceleracion)):

        raise ValueError(
            "Existen mediciones invalidas de aceleracion."
        )

    # El dispositivo debe permanecer quieto
    # durante los primeros segundos.
    mascara_reposo = tiempo < reposo_inicial

    if np.sum(mascara_reposo) < 2:

        raise ValueError(
            "Reposo inicial insuficiente."
        )

    referencia_reposo = np.mean(
        aceleracion[mascara_reposo]
    )

    # Eliminar la componente constante observada
    # durante el reposo inicial.
    #
    # Esto supone que el eje permanece vertical
    # y que la orientacion no cambia.
    aceleracion_lineal = sentido * (

        aceleracion - referencia_reposo

    )

    # Primera integracion: velocidad.
    velocidad_euler = metodo_euler(
        tiempo,
        aceleracion_lineal
    )

    velocidad_trapecios = metodo_trapecios(
        tiempo,
        aceleracion_lineal
    )

    # Segunda integracion: desplazamiento.
    posicion_euler = metodo_euler(
        tiempo,
        velocidad_euler
    )

    posicion_trapecios = metodo_trapecios(
        tiempo,
        velocidad_trapecios
    )

    # Guardar resultados.
    datos["tiempo_s"] = tiempo

    datos["aceleracion_lineal"] = (
        aceleracion_lineal
    )

    datos["velocidad_euler"] = velocidad_euler

    datos["velocidad_trapecios"] = (
        velocidad_trapecios
    )

    datos["posicion_euler"] = posicion_euler

    datos["posicion_trapecios"] = (
        posicion_trapecios
    )

    # Evaluar posibles saltos de secuencia.
    secuencia = datos["muestra"].to_numpy(
        dtype=np.int64
    )

    diferencias = np.diff(secuencia)

    if np.any(diferencias <= 0):

        raise ValueError(
            "Secuencia repetida o reinicio del ESP32."
        )

    muestras_perdidas = int(
        np.maximum(diferencias - 1, 0).sum()
    )

    resultados = {

        "muestras": len(datos),

        "duracion_s": float(tiempo[-1]),

        "frecuencia_real_hz": float(
            frecuencia_real
        ),

        "dt_promedio_s": float(np.mean(dt)),

        "dt_maximo_s": float(np.max(dt)),

        "saltos_de_secuencia": muestras_perdidas,

        "eje_vertical": eje,

        "sentido_eje": sentido,

        "calibracion_aplicada": bool(calibracion),

        "referencia_reposo": float(
            referencia_reposo
        ),

        "desplazamiento_euler_m": float(
            posicion_euler[-1]
        ),

        "desplazamiento_trapecios_m": float(
            posicion_trapecios[-1]
        ),

        "diferencia_entre_metodos_m": float(

            abs(
                posicion_euler[-1]
                - posicion_trapecios[-1]
            )

        )

    }

    # Estimacion independiente mediante presion.
    if "presion_pa" in datos.columns:

        presion = datos["presion_pa"].to_numpy(
            dtype=float
        )

        validas = (
            np.isfinite(presion)
            & (presion > 0)
        )

        if "bmp_nuevo" in datos.columns:

            nuevas = (
                datos["bmp_nuevo"].to_numpy() == 1
            )

        else:

            nuevas = np.ones(
                len(datos), dtype=bool
            )

        referencia_valida = (

            validas & nuevas & mascara_reposo

        )

        if np.any(referencia_valida):

            presion_ref = np.mean(
                presion[referencia_valida]
            )

            altura = altura_barometrica(
                presion,
                presion_ref
            )

            datos["altura_barometrica"] = altura

            finales = np.flatnonzero(
                np.isfinite(altura) & nuevas
            )

            if len(finales) > 0:

                resultados[
                    "altura_barometrica_m"
                ] = float(altura[finales[-1]])

    # Comparacion con una referencia real.
    if altura_real is not None:

        resultados["error_euler"] = calcular_error(
            posicion_euler[-1],
            altura_real
        )

        resultados["error_trapecios"] = (
            calcular_error(
                posicion_trapecios[-1],
                altura_real
            )
        )

        if "altura_barometrica_m" in resultados:

            resultados["error_barometrico"] = (
                calcular_error(
                    resultados[
                        "altura_barometrica_m"
                    ],
                    altura_real
                )
            )

    # Crear carpeta de resultados.
    carpeta = Path(salida)

    carpeta.mkdir(
        parents=True,
        exist_ok=True
    )

    archivo_csv = carpeta / "integracion.csv"

    archivo_json = carpeta / "metricas.json"

    if archivo_csv.exists() or archivo_json.exists():

        raise FileExistsError(
            "Ya existen resultados. Usa otra carpeta."
        )

    datos.to_csv(
        archivo_csv,
        index=False
    )

    with archivo_json.open(
        "x",
        encoding="utf-8"
    ) as archivo:

        json.dump(
            resultados,
            archivo,
            indent=4,
            ensure_ascii=False
        )

    print(
        json.dumps(
            resultados,
            indent=4,
            ensure_ascii=False
        )
    )

    print(f"Resultados guardados en: {carpeta}")


# =====================================================
# EJECUCION PRINCIPAL
# =====================================================

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Integracion numerica de sensores"
    )

    parser.add_argument(
        "--csv",
        required=True
    )

    parser.add_argument(
        "--eje",
        choices=["x", "y", "z"],
        default="z"
    )

    parser.add_argument(
        "--salida",
        required=True
    )

    parser.add_argument(
        "--calibracion"
    )

    parser.add_argument(
        "--altura-real",
        type=float
    )

    parser.add_argument(
        "--reposo-inicial",
        type=float,
        default=5.0
    )

    parser.add_argument(
        "--sentido",
        type=int,
        choices=[-1, 1],
        default=1
    )

    args = parser.parse_args()

    procesar_datos(
        args.csv,
        args.eje,
        args.salida,
        args.calibracion,
        args.altura_real,
        args.reposo_inicial,
        args.sentido
    )
