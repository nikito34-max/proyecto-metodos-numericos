
# =====================================================
# PROYECTO A - NAVEGACION INERCIAL
# Escuela Politecnica Nacional
# Asignatura: Metodos Numericos
#
# Desarrollo: Nikolai Ortega y Adrian Cedeno
#
# Objetivo:
# Generar graficas de las mediciones experimentales
# y comparar los metodos de Euler y trapecios.
#
# Estado: pendiente de validacion experimental.
# =====================================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import argparse

from pathlib import Path


def guardar_grafica(figura, carpeta, nombre):

    ruta = carpeta / nombre

    figura.tight_layout()

    figura.savefig(
        ruta,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(figura)

    print(f"Grafica guardada: {ruta}")


def graficar_series(
    datos,
    tiempo,
    columnas,
    etiquetas,
    titulo,
    unidad,
    carpeta,
    nombre
):

    figura, ax = plt.subplots(
        figsize=(12, 6)
    )

    colores = [
        "#2563eb",
        "#dc2626",
        "#16a34a"
    ]

    series_validas = 0

    for i, (columna, etiqueta) in enumerate(
        zip(columnas, etiquetas)
    ):

        if columna not in datos.columns:
            continue

        valores = datos[columna].to_numpy(
            dtype=float
        )

        if not np.any(np.isfinite(valores)):
            continue

        ax.plot(
            tiempo,
            valores,
            label=etiqueta,
            color=colores[i % len(colores)],
            linewidth=1
        )

        series_validas += 1

    if series_validas == 0:

        plt.close(figura)

        print(
            f"Sin datos validos para: {titulo}"
        )

        return

    ax.set_title(titulo, fontsize=15)

    ax.set_xlabel("Tiempo (s)")

    ax.set_ylabel(unidad)

    ax.grid(
        True,
        alpha=0.3
    )

    ax.legend()

    guardar_grafica(
        figura,
        carpeta,
        nombre
    )


def graficar_muestreo(
    tiempo,
    carpeta
):

    intervalos = np.diff(tiempo) * 1000

    figura, ax = plt.subplots(
        figsize=(12, 6)
    )

    ax.plot(
        tiempo[1:],
        intervalos,
        label="Intervalo real",
        color="#2563eb",
        linewidth=1
    )

    ax.axhline(
        y=10,
        color="#dc2626",
        linestyle="--",
        label="Intervalo objetivo: 10 ms"
    )

    ax.set_title(
        "Estabilidad de la frecuencia de muestreo"
    )

    ax.set_xlabel("Tiempo (s)")

    ax.set_ylabel("Intervalo entre muestras (ms)")

    ax.grid(True, alpha=0.3)

    ax.legend()

    guardar_grafica(
        figura,
        carpeta,
        "06_muestreo.png"
    )


def graficar_eventos(
    datos,
    tiempo,
    carpeta
):

    if "evento" not in datos.columns:
        return

    figura, ax = plt.subplots(
        figsize=(12, 4)
    )

    eventos = datos["evento"].to_numpy()

    ax.step(
        tiempo,
        eventos,
        where="post",
        color="#7c3aed",
        label="Pulsador"
    )

    ax.set_title("Registro de eventos")

    ax.set_xlabel("Tiempo (s)")

    ax.set_ylabel("Evento")

    ax.set_yticks([0, 1])

    ax.grid(True, alpha=0.3)

    ax.legend()

    guardar_grafica(
        figura,
        carpeta,
        "07_eventos.png"
    )


def generar_graficas(ruta, salida):

    datos = pd.read_csv(ruta)

    carpeta = Path(salida)

    carpeta.mkdir(
        parents=True,
        exist_ok=True
    )

    if len(datos) < 2:

        raise ValueError(
            "No existen suficientes mediciones."
        )

    if "tiempo_s" in datos.columns:

        tiempo = datos["tiempo_s"].to_numpy(
            dtype=float
        )

    else:

        tiempo = datos["tiempo_us"].to_numpy(
            dtype=float
        )

        tiempo = (tiempo - tiempo[0]) / 1e6

    if not np.all(np.isfinite(tiempo)):

        raise ValueError(
            "Marcas temporales invalidas."
        )

    if np.any(np.diff(tiempo) <= 0):

        raise ValueError(
            "Las marcas temporales no son crecientes."
        )

    # Grafica de aceleracion.
    graficar_series(
        datos,
        tiempo,
        ["ax", "ay", "az"],
        ["Eje X", "Eje Y", "Eje Z"],
        "Aceleracion registrada",
        "Aceleracion (m/s²)",
        carpeta,
        "01_aceleracion.png"
    )

    # Grafica del giroscopio.
    graficar_series(
        datos,
        tiempo,
        ["gx", "gy", "gz"],
        ["Eje X", "Eje Y", "Eje Z"],
        "Velocidad angular registrada",
        "Velocidad angular (rad/s)",
        carpeta,
        "02_giroscopio.png"
    )

    # Seleccionar consultas nuevas del barometro.
    if "bmp_nuevo" in datos.columns:

        mascara = datos["bmp_nuevo"] == 1

        datos_bmp = datos.loc[mascara]

        tiempo_bmp = tiempo[mascara.to_numpy()]

    else:

        datos_bmp = datos

        tiempo_bmp = tiempo

    # Grafica de presion.
    graficar_series(
        datos_bmp,
        tiempo_bmp,
        ["presion_pa"],
        ["Presion"],
        "Presion atmosferica",
        "Presion (Pa)",
        carpeta,
        "03_presion.png"
    )

    # Grafica de temperatura.
    graficar_series(
        datos_bmp,
        tiempo_bmp,
        ["temperatura_c"],
        ["Temperatura"],
        "Temperatura del barometro",
        "Temperatura (°C)",
        carpeta,
        "04_temperatura.png"
    )

    # Aceleracion despues de retirar el valor basal.
    graficar_series(
        datos,
        tiempo,
        ["aceleracion_lineal"],
        ["Aceleracion lineal estimada"],
        "Aceleracion vertical corregida",
        "Aceleracion (m/s²)",
        carpeta,
        "05_aceleracion_lineal.png"
    )

    graficar_muestreo(
        tiempo,
        carpeta
    )

    graficar_eventos(
        datos,
        tiempo,
        carpeta
    )

    # Comparacion de velocidades.
    graficar_series(
        datos,
        tiempo,
        [
            "velocidad_euler",
            "velocidad_trapecios"
        ],
        [
            "Euler",
            "Trapecios"
        ],
        "Comparacion de velocidades estimadas",
        "Velocidad (m/s)",
        carpeta,
        "08_velocidad.png"
    )

    # Comparacion de desplazamientos.
    graficar_series(
        datos,
        tiempo,
        [
            "posicion_euler",
            "posicion_trapecios",
            "altura_barometrica"
        ],
        [
            "Euler",
            "Trapecios",
            "Barometro"
        ],
        "Comparacion del desplazamiento vertical",
        "Desplazamiento (m)",
        carpeta,
        "09_desplazamiento.png"
    )

    frecuencia = (
        (len(tiempo) - 1)
        / (tiempo[-1] - tiempo[0])
    )

    print("\nPROCESAMIENTO FINALIZADO")

    print(f"Muestras: {len(datos)}")

    print(
        f"Frecuencia promedio: "
        f"{frecuencia:.3f} Hz"
    )

    print(f"Resultados: {carpeta}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Graficas del Proyecto A"
    )

    parser.add_argument(
        "--csv",
        required=True
    )

    parser.add_argument(
        "--salida",
        required=True
    )

    args = parser.parse_args()

    generar_graficas(
        args.csv,
        args.salida
    )
