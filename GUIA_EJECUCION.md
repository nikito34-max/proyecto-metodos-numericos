
# GUÍA DE INSTALACIÓN Y EJECUCIÓN

## Proyecto A — Navegación Inercial
Escuela Politécnica Nacional
Asignatura: Métodos Numéricos

## 1. Requisitos de software

| Herramienta | Versión utilizada |
|---|---|
| Arduino IDE | 2.3.11 |
| Espressif ESP32 | 3.3.13 |
| Adafruit MPU6050 | 2.2.9 |
| Adafruit BMP280 Library | 3.0.0 |
| Adafruit Unified Sensor | 1.1.15 |
| Adafruit BusIO | 1.17.4 |
| Python | 3.14.10 |
| Git | 2.56.0 |
| Visual Studio Code | 1.147.0 |

## 2. Clonar el repositorio

```bash
git clone https://github.com/nikito34-max/proyecto-metodos-numericos.git
cd proyecto-metodos-numericos
```

## 3. Instalar dependencias de Python

En Windows:

```bash
py -m pip install -r requirements.txt
```

En Linux, se recomienda utilizar un entorno virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 4. Configurar Arduino IDE

Agregar la siguiente URL en Preferences,
Additional boards manager URLs:

https://espressif.github.io/arduino-esp32/package_esp32_index.json

Instalar el paquete ESP32 de Espressif Systems.

Instalar las bibliotecas Adafruit indicadas
en la sección de requisitos.

Seleccionar ESP32 Dev Module para la
configuración preliminar.

Confirmar el modelo físico antes de cargar
los programas.

## 5. Verificar el prototipo

Con el circuito desconectado de la alimentación:

- Revisar las soldaduras.
- Comprobar las conexiones.
- Verificar los voltajes de alimentación.
- Confirmar los modelos de los sensores.
- Conectar el ESP32 mediante un cable USB de datos.

## 6. Cargar el firmware

Ejecutar los programas en el siguiente orden:

| Programa | Objetivo |
|---|---|
| 00_Prueba_USB.ino | Verificar comunicación serial. |
| 01_Escaner_I2C.ino | Detectar dispositivos I2C. |
| 02_Registro_Sensores.ino | Registrar mediciones. |

Los dos primeros programas utilizan 115200 baudios.

El firmware principal utiliza 921600 baudios.

## 7. Identificar el puerto serial

```bash
python -m serial.tools.list_ports
```

En Windows el puerto puede ser COM4, COM5 u otro.

En Linux puede ser /dev/ttyACM0 o /dev/ttyUSB0.

Utilizar el puerto correspondiente al ESP32.

Cerrar el Monitor Serial antes de iniciar
la captura mediante Python.

## 8. Capturar datos experimentales

Los siguientes comandos son ejemplos para Windows.
Sustituir COM5 por el puerto real.

### Prueba inicial

```bash
py software/captura.py --puerto COM5 --segundos 120 --salida datos/prueba.csv
```

### Experimento en reposo

```bash
py software/captura.py --puerto COM5 --segundos 3600 --salida datos/reposo.csv
```

Mantener el dispositivo inmóvil durante el ensayo.

## 9. Caracterización del ruido

```bash
py software/calibracion.py --reposo datos/reposo.csv --salida resultados/ruido.json
```

## 10. Calibración de seis caras

Crear seis archivos de mediciones:

- datos/calibracion/xp.csv
- datos/calibracion/xn.csv
- datos/calibracion/yp.csv
- datos/calibracion/yn.csv
- datos/calibracion/zp.csv
- datos/calibracion/zn.csv

Registrar aproximadamente 60 segundos por orientación.

```bash
py software/calibracion.py --seis-caras datos/calibracion --salida resultados/calibracion.json
```

## 11. Integración numérica

Registrar un experimento de movimiento vertical
en datos/ascensor.csv.

Mantener el dispositivo inmóvil durante los
primeros cinco segundos y conservar su orientación.

```bash
py software/integracion.py --csv datos/ascensor.csv --eje z --reposo-inicial 5 --calibracion resultados/calibracion.json --salida resultados/ascensor
```

El programa implementa:

- Método de Euler.
- Método de trapecios.
- Estimación de velocidad.
- Estimación de desplazamiento vertical.
- Estimación de altura barométrica.
- Evaluación de frecuencia de muestreo.

## 12. Generación de gráficas

```bash
py software/graficas.py --csv resultados/ascensor/integracion.csv --salida resultados/ascensor/graficas
```

## 13. Verificaciones realizadas

Fecha: 26 de noviembre de 2026.

| Programa | Resultado |
|---|---|
| 00_Prueba_USB.ino | Compilación exitosa |
| 01_Escaner_I2C.ino | Compilación exitosa |
| 02_Registro_Sensores.ino | Compilación exitosa |
| captura.py | Sintaxis correcta |
| calibracion.py | Sintaxis correcta |
| integracion.py | Sintaxis correcta |
| graficas.py | Sintaxis correcta |

Prueba matemática con aceleración constante:

Euler: [0. 2. 4. 6.]

Trapecios: [0. 2. 4. 6.]

Ambos métodos reprodujeron el resultado esperado
para el caso matemático evaluado.

Esta prueba no corresponde a mediciones físicas.

## 14. Limitaciones de la versión preliminar

- Hardware definitivo pendiente de confirmación.
- Validación experimental pendiente.
- Frecuencia objetivo de 100 Hz por comprobar.
- Almacenamiento microSD no implementado.
- Registros crudos originales pendientes de incorporar.
- Integración vertical con orientación fija.
- Sin compensación dinámica de inclinación.
- Captura de datos mediante USB Serial.
- Pruebas completas del software pendientes.

No presentar datos simulados como resultados reales.
