
# =====================================================
# PROYECTO A - NAVEGACION INERCIAL
# Escuela Politecnica Nacional
# Asignatura: Metodos Numericos
#
# Desarrollo: Nikolai Ortega y Adrian Cedeno
#
# Objetivo:
# Capturar las mediciones del ESP32 mediante USB
# y almacenarlas en archivos CSV.
#
# Estado: pendiente de validacion experimental.
# =====================================================

import serial
import csv
import time
import argparse

from pathlib import Path
from datetime import datetime


BAUDIOS = 921600

COLUMNAS = [
    "muestra",
    "tiempo_us",
    "ax",
    "ay",
    "az",
    "gx",
    "gy",
    "gz",
    "presion_pa",
    "temperatura_c",
    "evento",
    "bmp_nuevo"
]


def capturar_datos(puerto, duracion, salida):

    archivo = Path(salida)

    archivo.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    muestras = 0
    descartadas = 0
    metadatos = []

    tiempo_inicial = time.monotonic()

    print("=" * 50)
    print("PROYECTO A - CAPTURA DE DATOS")
    print("=" * 50)

    print(f"Puerto: {puerto}")
    print(f"Baudios: {BAUDIOS}")
    print(f"Duracion: {duracion} segundos")
    print(f"Archivo: {archivo}")

    try:

        with serial.Serial(
            puerto,
            BAUDIOS,
            timeout=1
        ) as esp32:

            with open(
                archivo,
                "x",
                newline="",
                encoding="utf-8"
            ) as csvfile:

                escritor = csv.writer(csvfile)
                escritor.writerow(COLUMNAS)

                print("Capturando mediciones...")
                print("Ctrl+C para finalizar.")

                tiempo_inicial = time.monotonic()

                try:

                    while (
                        time.monotonic()
                        - tiempo_inicial < duracion
                    ):

                        linea = esp32.readline()

                        linea = linea.decode(
                            "utf-8",
                            errors="replace"
                        ).strip()

                        if not linea:
                            continue

                        if linea.startswith("#"):
                            metadatos.append(linea)
                            print(linea)
                            continue

                        if linea.startswith("muestra,"):
                            continue

                        valores = linea.split(",")

                        if len(valores) != len(COLUMNAS):
                            descartadas += 1
                            continue

                        try:

                            int(valores[0])
                            int(valores[1])

                            for valor in valores[2:10]:
                                float(valor)

                            if int(valores[10]) not in (0, 1):
                                raise ValueError()

                            if int(valores[11]) not in (0, 1):
                                raise ValueError()

                        except ValueError:
                            descartadas += 1
                            continue

                        escritor.writerow(valores)

                        muestras += 1

                        if muestras % 100 == 0:

                            csvfile.flush()

                            print(
                                f"Muestras guardadas: "
                                f"{muestras}",
                                end="\r"
                            )

                except KeyboardInterrupt:

                    print("\nCaptura detenida manualmente.")

    except serial.SerialException as error:

        print(f"Error de comunicacion: {error}")
        print("Verifica el puerto COM.")
        print("Cierra el Monitor Serial de Arduino.")

        return

    except FileExistsError:

        print("El archivo ya existe.")
        print("Utiliza otro nombre para no perder datos.")

        return

    tiempo_total = time.monotonic() - tiempo_inicial

    resumen = [
        f"Fecha: {datetime.now().isoformat()}",
        f"Puerto: {puerto}",
        f"Duracion de captura: {tiempo_total:.3f} s",
        f"Muestras guardadas: {muestras}",
        f"Lineas descartadas: {descartadas}",
        "",
        "Metadatos del firmware:",
        *metadatos
    ]

    archivo_meta = archivo.with_suffix(".meta.txt")

    archivo_meta.write_text(
        "\n".join(resumen),
        encoding="utf-8"
    )

    print("\n" + "=" * 50)
    print("CAPTURA FINALIZADA")
    print("=" * 50)

    for linea in resumen[:5]:
        print(linea)

    print(f"CSV guardado en: {archivo}")
    print(f"Metadatos: {archivo_meta}")

    if muestras == 0:
        print("ADVERTENCIA: No se recibieron mediciones.")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Captura de datos del ESP32"
    )

    parser.add_argument(
        "--puerto",
        required=True
    )

    parser.add_argument(
        "--segundos",
        type=float,
        default=120
    )

    parser.add_argument(
        "--salida",
        required=True
    )

    args = parser.parse_args()

    if args.segundos <= 0:
        parser.error("La duracion debe ser positiva.")

    capturar_datos(
        args.puerto,
        args.segundos,
        args.salida
    )

