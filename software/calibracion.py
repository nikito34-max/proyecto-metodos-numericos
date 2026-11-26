
# =====================================================
# PROYECTO A - NAVEGACION INERCIAL
# Escuela Politecnica Nacional
# Asignatura: Metodos Numericos
#
# Desarrollo: Nikolai Ortega y Adrian Cedeno
#
# Objetivo:
# Caracterizar el ruido, estimar el sesgo y
# calibrar el acelerometro mediante seis caras.
#
# Estado: pendiente de validacion experimental.
# =====================================================

import numpy as np
import pandas as pd
import argparse
import json

from pathlib import Path


GRAVEDAD = 9.80665

EJES = ["ax", "ay", "az", "gx", "gy", "gz"]


def analizar_reposo(ruta):

    datos = pd.read_csv(ruta)

    resultados = {}

    for eje in EJES:

        valores = datos[eje].to_numpy(dtype=float)
        valores = valores[np.isfinite(valores)]

        if len(valores) < 2:

            raise ValueError(
                f"Datos insuficientes para {eje}"
            )

        resultados[eje] = {

            "muestras_validas": len(valores),

            "media": float(np.mean(valores)),

            "desviacion_estandar": float(
                np.std(valores, ddof=1)
            ),

            "varianza": float(
                np.var(valores, ddof=1)
            ),

            "minimo": float(np.min(valores)),

            "maximo": float(np.max(valores))

        }

    return resultados


def calibrar_seis_caras(carpeta):

    carpeta = Path(carpeta)

    configuraciones = {

        "x": ("xp.csv", "xn.csv", "ax"),

        "y": ("yp.csv", "yn.csv", "ay"),

        "z": ("zp.csv", "zn.csv", "az")

    }

    calibracion = {}

    for eje, archivos in configuraciones.items():

        positivo, negativo, columna = archivos

        datos_pos = pd.read_csv(
            carpeta / positivo
        )

        datos_neg = pd.read_csv(
            carpeta / negativo
        )

        pos = datos_pos[columna].to_numpy(
            dtype=float
        )

        neg = datos_neg[columna].to_numpy(
            dtype=float
        )

        pos = pos[np.isfinite(pos)]
        neg = neg[np.isfinite(neg)]

        if len(pos) < 2 or len(neg) < 2:

            raise ValueError(
                f"Mediciones insuficientes en eje {eje}"
            )

        media_pos = float(np.mean(pos))

        media_neg = float(np.mean(neg))

        # Calculo del sesgo.
        sesgo = (media_pos + media_neg) / 2

        # Calculo de la sensibilidad experimental.
        sensibilidad = (
            media_pos - media_neg
        ) / 2

        if sensibilidad <= GRAVEDAD / 2:

            raise ValueError(
                f"Revisar orientacion del eje {eje}"
            )

        # Factor de correccion de escala.
        factor = GRAVEDAD / sensibilidad

        calibracion[eje] = {

            "media_positiva": media_pos,

            "media_negativa": media_neg,

            "sesgo": sesgo,

            "sensibilidad": sensibilidad,

            "factor_escala": factor

        }

    return calibracion


def aplicar_calibracion(datos, calibracion):

    corregidos = datos.copy()

    for eje in ["x", "y", "z"]:

        sesgo = calibracion[eje]["sesgo"]

        factor = calibracion[eje]["factor_escala"]

        corregidos[f"a{eje}_cal"] = (

            corregidos[f"a{eje}"] - sesgo

        ) * factor

    return corregidos


def guardar_resultados(resultados, salida):

    archivo = Path(salida)

    archivo.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with archivo.open(
        "x",
        encoding="utf-8"
    ) as f:

        json.dump(
            resultados,
            f,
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

    print(f"Resultados guardados en: {archivo}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Calibracion de sensores"
    )

    grupo = parser.add_mutually_exclusive_group(
        required=True
    )

    grupo.add_argument("--reposo")

    grupo.add_argument("--seis-caras")

    parser.add_argument(
        "--salida",
        required=True
    )

    args = parser.parse_args()

    if args.reposo:

        resultados = analizar_reposo(
            args.reposo
        )

    else:

        resultados = calibrar_seis_caras(
            args.seis_caras
        )

    guardar_resultados(
        resultados,
        args.salida
    )

