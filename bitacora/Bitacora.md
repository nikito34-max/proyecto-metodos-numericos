

# BITÁCORA DE DESARROLLO

## PROYECTO A — NAVEGACIÓN INERCIAL

**Institución:** Escuela Politécnica Nacional  
**Asignatura:** Métodos Numéricos  
**Periodo:** 2026  
**Etapa:** Primer bimestre  
**Periodo documentado:** 23 al 26 de noviembre de 2026  
**Repositorio:** https://github.com/nikito34-max/proyecto-metodos-numericos

---

## 1. Integrantes del equipo

| N.º | Integrante | Responsabilidad principal |
|---|---|---|
| 1 | Felipe Jeremias Aramendiz Collaguazo | Ensamblaje electrónico y construcción del prototipo. |
| 2 | Leandro David Castro Paredes | Informe técnico y diagrama electrónico. |
| 3 | Adrian Paul Cedeño Guerrero | Programación, GitHub y bitácora. |
| 4 | Nikolai Gabriel Ortega Chugchilan | Organización, planificación y programación. |

## 2. Objetivo de la bitácora

Registrar cronológicamente el proceso de desarrollo del proyecto,
desde su planificación hasta la validación experimental,
documentando las actividades, decisiones técnicas, responsabilidades,
dificultades, soluciones y resultados obtenidos.

Las fechas de planificación y adquisición inicial de materiales
son aproximadas y deben ser ratificadas por los integrantes.
Las fechas de las pruebas técnicas y de GitHub cuentan con
registros de terminal y capturas de pantalla.

---

## 3. Registro cronológico de actividades

### Jornada 1 — Lunes 23 de noviembre de 2026

**Etapa:** Planificación inicial.
**Fecha aproximada, pendiente de ratificación.**

| Actividad | Responsable | Resultado |
|---|---|---|
| Análisis del enunciado | Equipo | Identificación de los requisitos del proyecto. |
| Selección del Proyecto A | Equipo | Elección de navegación inercial. |
| Planificación de actividades | Nikolai | Organización preliminar del desarrollo. |
| Investigación de componentes | Nikolai | Identificación de sensores y microcontrolador. |
| Definición de tecnologías | Nikolai y Adrian | Propuesta de ESP32, C++ y Python. |
| Distribución de responsabilidades | Equipo | Organización por áreas de trabajo. |

**Decisiones técnicas:**

- Utilizar ESP32 como unidad de adquisición.
- Utilizar sensores inerciales y barométricos.
- Emplear Python para los métodos numéricos.
- Mantener un repositorio colaborativo.
- Priorizar las pruebas físicas y la reproducibilidad.

---

### Jornada 2 — Martes 24 de noviembre de 2026

**Etapa:** Investigación y adquisición de materiales.
**Fecha aproximada, pendiente de ratificación.**

| Actividad | Responsable | Resultado |
|---|---|---|
| Búsqueda de tiendas de electrónica | Equipo | Consulta de disponibilidad de componentes en Quito. |
| Investigación de precios | Equipo | Evaluación preliminar del presupuesto. |
| Consulta de especificaciones | Nikolai | Revisión de voltajes y protocolos. |
| Búsqueda del módulo GY-91 | Equipo | Disponibilidad limitada del módulo completo. |
| Evaluación de sensores alternativos | Nikolai | Consideración de MPU-6050, MPU-6500 e ICM-20948. |
| Compra inicial de materiales | Equipo | Adquisición del ESP32, BMP280 y accesorios. |
| Planificación del ensamblaje | Felipe | Identificación de componentes que requieren soldadura. |

**Problemas encontrados:**

No se consiguió inicialmente el módulo GY-91 completo.
Por este motivo se consideró adquirir el sensor inercial
y el barómetro por separado.

También surgieron dudas relacionadas con los voltajes y
niveles lógicos del lector microSD.

**Soluciones propuestas:**

- Adquirir módulos independientes compatibles.
- Utilizar comunicación I2C para los sensores.
- Utilizar SPI para el lector microSD.
- Verificar la compatibilidad con señales de 3.3 V.
- Posponer la compra de la caja hasta conocer las
  dimensiones definitivas del prototipo.

**Establecimientos visitados y precios reales:**

Pendiente de completar con información del equipo.

---

### Jornada 3 — Miércoles 25 de noviembre de 2026

**Etapa:** Configuración del entorno y primera prueba del ESP32.

| Actividad | Responsable | Resultado |
|---|---|---|
| Descarga de Arduino IDE | Nikolai | Instalador obtenido para Linux. |
| Ejecución del AppImage | Nikolai | Error de incompatibilidad GLIBC. |
| Instalación mediante Flatpak | Nikolai | Arduino IDE instalado correctamente. |
| Configuración de Espressif | Nikolai | Soporte para ESP32 instalado. |
| Conexión USB | Nikolai | Dispositivo detectado como /dev/ttyACM0. |
| Primera compilación | Nikolai | Código compilado correctamente. |
| Diagnóstico de permisos | Nikolai | Identificación del grupo dialout. |
| Configuración de permisos | Nikolai | Acceso al puerto serial habilitado. |
| Carga del firmware | Nikolai | Escritura y verificación exitosa. |
| Prueba del Monitor Serial | Nikolai | Comunicación a 115200 baudios confirmada. |
| Preparación de soldaduras | Equipo | Identificación de pines pendientes de soldar. |

#### Problema técnico 01 — Incompatibilidad GLIBC

Durante la ejecución de Arduino IDE mediante AppImage
se produjeron errores relacionados con las bibliotecas
GLIBC de Fedora Linux.

**Solución aplicada:** instalación mediante Flatpak y Flathub.

**Resultado:** Arduino IDE se ejecutó correctamente sin
modificar las bibliotecas fundamentales del sistema.

#### Problema técnico 02 — Permisos del puerto serial

Durante la carga del firmware apareció el error:

    Permission denied: /dev/ttyACM0

Se comprobó que el puerto pertenecía al grupo dialout.

Se ejecutó el siguiente comando:

    sudo usermod -aG dialout "$USER"

Un intento de activar los permisos mediante newgrp
produjo dificultades adicionales con Flatpak.

Finalmente se reinició el computador y se comprobó
que el grupo dialout estaba activo.

**Resultado:** carga exitosa del programa en el ESP32.

#### Primera prueba de programación

Se utilizó un programa básico en C++ que empleaba:

- Serial.begin()
- Serial.println()
- millis()
- delay()

El Monitor Serial mostró los siguientes valores:

    Tiempo: 96010 milisegundos
    Tiempo: 97010 milisegundos
    Tiempo: 98010 milisegundos
    Tiempo: 99010 milisegundos
    Tiempo: 100010 milisegundos

**Conclusión:**

Se verificó el funcionamiento del microcontrolador,
su comunicación USB y la generación de marcas temporales.

Esta prueba no corresponde todavía a mediciones
inerciales ni barométricas.

---

### Jornada 4 — Jueves 26 de noviembre de 2026

**Etapa:** Desarrollo colaborativo, electrónica y documentación.

| Actividad | Responsable | Estado |
|---|---|---|
| Inicio del diseño virtual en Wokwi | Nikolai | Iniciado |
| Definición de conexiones electrónicas | Equipo | Propuesta preparada |
| Soldadura de componentes | Felipe | En desarrollo |
| Ensamblaje del prototipo | Felipe | Pendiente de validación |
| Desarrollo del diagrama electrónico | Leandro | Responsabilidad asignada |
| Elaboración del informe técnico | Leandro | Responsabilidad asignada |
| Desarrollo del firmware | Nikolai y Adrian | En desarrollo |
| Desarrollo del procesamiento numérico | Nikolai y Adrian | Pendiente de validación |
| Creación del repositorio GitHub | Nikolai | Completado |
| Instalación y verificación de Git | Adrian | Completado |
| Clonación del repositorio | Adrian | Completado |
| Configuración de Visual Studio Code | Adrian | Completado |
| Configuración de identidad Git | Adrian | Completado |
| Elaboración del README | Adrian | Completado |
| Creación del primer commit | Adrian | Completado |
| Resolución del error HTTP 403 | Nikolai y Adrian | Completado |
| Primera publicación en GitHub | Adrian | Completado |
| Organización de carpetas | Adrian | Completado |
| Elaboración de la bitácora inicial | Adrian | Completado |

#### Registro de colaboración en GitHub

| Campo | Información |
|---|---|
| Fecha | 26/11/2026 |
| Hora inicial aproximada | 09:18 |
| Plataforma | GitHub |
| Sistema operativo | Windows |
| Propietario del repositorio | Nikolai |
| Colaborador | Adrian |
| Usuario del colaborador | Nemphisto |
| Versión de Git | 2.56.0 |
| Versión de VS Code | 1.147.0 |
| Rama principal | main |
| Primer commit | 7279751 |

#### Problema técnico 03 — Error HTTP 403

Durante el primer intento de publicación se produjo
un error de autorización:

    Permission denied to Nemphisto.
    The requested URL returned error: 403.

Se determinó que el colaborador no contaba todavía
con permisos de escritura en el repositorio.

**Solución aplicada:**

El propietario envió una invitación de colaboración.
Una vez aceptada, se ejecutó nuevamente:

    git push -u origin main

**Resultado:**

El primer commit se publicó correctamente y se
estableció el seguimiento de la rama origin/main.

No fue necesario eliminar archivos, repetir el commit
ni crear un repositorio adicional.

---

## 4. Inventario de materiales

| Componente | Cantidad | Estado inicial |
|---|---:|---|
| ESP32 DevKit | 1 | Adquirido y probado |
| BMP280 | 1 | Adquirido |
| Sensor inercial | 1 | Confirmar modelo definitivo |
| Pulsador | 1 | Adquirido |
| Protoboard mediana | 1 | Disponible mediante préstamo |
| Dupont macho-macho | 10 | Adquiridos |
| Dupont macho-hembra | 10 | Adquiridos |
| Cable USB de datos | 1 | Adquirido |
| Lector microSD SPI | 1 | Confirmar adquisición |
| Tarjeta microSD | 1 | Confirmar adquisición |
| Power bank | 1 | Confirmar disponibilidad |
| Caja rígida | 1 | Compra posterior |
| Elementos de fijación | 1 juego | Pendiente |
| Flexómetro | 1 | Confirmar disponibilidad |

El inventario deberá actualizarse con los materiales
definitivamente utilizados en el prototipo.

---

## 5. Diseño electrónico

### Conexiones propuestas

| Componente | Pin | ESP32 |
|---|---|---|
| BMP280 | VIN | 3V3 |
| BMP280 | GND | GND |
| BMP280 | SDA | GPIO 21 |
| BMP280 | SCL | GPIO 22 |
| MPU-6050, si es el modelo adquirido | VCC | 3V3 |
| MPU-6050 | GND | GND |
| MPU-6050 | SDA | GPIO 21 |
| MPU-6050 | SCL | GPIO 22 |
| Pulsador | Contacto 1 | GPIO 27 |
| Pulsador | Contacto opuesto | GND |
| microSD SPI | SCK | GPIO 18 |
| microSD SPI | MISO | GPIO 19 |
| microSD SPI | MOSI | GPIO 23 |
| microSD SPI | CS | GPIO 5 |
| microSD SPI | GND | GND |
| microSD SPI | VCC | Verificar módulo |

**Responsables:**

- Felipe: montaje físico.
- Leandro: representación gráfica del circuito.
- Nikolai y Adrian: configuración mediante software.

Las conexiones deben comprobarse con los modelos reales
de los módulos antes de alimentar el circuito.

---

## 6. Distribución de responsabilidades

| Área de trabajo | Responsable principal |
|---|---|
| Coordinación general | Nikolai |
| Planificación | Nikolai |
| Investigación de componentes | Equipo |
| Adquisición de materiales | Equipo |
| Soldadura | Felipe |
| Ensamblaje electrónico | Felipe |
| Firmware C++ | Nikolai y Adrian |
| Software Python | Nikolai y Adrian |
| Procesamiento numérico | Nikolai y Adrian |
| Diagrama electrónico | Leandro |
| Informe técnico | Leandro |
| Administración de GitHub | Nikolai |
| Organización del repositorio | Adrian |
| Bitácora | Adrian |
| Pruebas experimentales | Equipo |
| Presentación y defensa | Equipo |

---

## 7. Registro de problemas y soluciones

| N.º | Problema | Solución | Estado |
|---|---|---|---|
| 1 | Disponibilidad limitada del GY-91 | Buscar sensores independientes. | Alternativas identificadas |
| 2 | Dudas sobre voltaje de microSD | Verificar alimentación y niveles SPI. | Pendiente de validación |
| 3 | Incompatibilidad GLIBC | Instalar Arduino IDE mediante Flatpak. | Resuelto |
| 4 | Permisos del puerto serial | Incorporar el usuario al grupo dialout. | Resuelto |
| 5 | Incompatibilidad de sesión newgrp con Flatpak | Reiniciar el computador. | Resuelto |
| 6 | Pines sin soldar | Coordinar la soldadura de los módulos. | En desarrollo |
| 7 | Error HTTP 403 de GitHub | Conceder permisos de colaborador. | Resuelto |
| 8 | Falta de dimensiones definitivas | Posponer la compra de la caja. | Decisión adoptada |

---

## 8. Registro de experimentos

| Experimento | Objetivo | Duración prevista | Estado |
|---|---|---|---|
| Prueba USB | Verificar funcionamiento del ESP32 | Prueba inicial | Completado |
| Escaneo I2C | Identificar sensores | Prueba inicial | Pendiente de verificar |
| Registro de datos | Evaluar adquisición | Según ensayo | Pendiente de verificar |
| Reposo | Caracterizar ruido y sesgo | 60 minutos | Pendiente |
| Seis caras | Calibrar el acelerómetro | 1 minuto por cara | Pendiente |
| Ascensor | Comparar desplazamiento con altura real | Según recorridos | Pendiente |

Los resultados serán incorporados una vez ejecutados
los experimentos y guardados los datos correspondientes.

---

## 9. Métodos numéricos previstos

| Método | Aplicación |
|---|---|
| Media aritmética | Estimación del sesgo |
| Desviación estándar | Caracterización del ruido |
| Calibración de seis caras | Corrección de sesgo y escala |
| Método de Euler | Integración de aceleración y velocidad |
| Método de trapecios | Integración numérica alternativa |
| Error absoluto | Comparación con una referencia real |
| Error relativo | Evaluación porcentual de precisión |

---

## 10. Uso de inteligencia artificial

Durante el desarrollo se utilizó ChatGPT como herramienta
de apoyo para:

- Interpretación del enunciado.
- Organización y planificación.
- Investigación de componentes.
- Propuestas de conexiones electrónicas.
- Desarrollo preliminar de código.
- Resolución de errores técnicos.
- Configuración de Git y GitHub.
- Estructuración de documentación.

### Verificación y corrección de recomendaciones

La recomendación inicial de ejecutar Arduino IDE mediante
AppImage no funcionó correctamente en Fedora debido
a incompatibilidades GLIBC.

El equipo verificó el problema mediante la ejecución real
del programa y los mensajes de la terminal.

Posteriormente se corrigió el procedimiento mediante
la instalación con Flatpak.

Asimismo, la recomendación de utilizar newgrp para activar
los permisos del puerto serial generó dificultades con
el entorno Flatpak.

El problema se resolvió reiniciando el computador.

Estas experiencias demuestran la necesidad de comprobar
experimentalmente las recomendaciones generadas por IA.

No se utilizarán datos simulados o inventados como
resultados experimentales reales.

---

## 11. Control de entregables

| Entregable | Responsable | Estado |
|---|---|---|
| README.md | Adrian | Elaborado |
| Bitácora | Adrian | En actualización |
| Repositorio GitHub | Nikolai y Adrian | Operativo |
| Firmware ESP32 | Nikolai y Adrian | En desarrollo |
| Código Python | Nikolai y Adrian | En desarrollo |
| Prototipo electrónico | Felipe | En ensamblaje |
| Diagrama del circuito | Leandro | Pendiente de incorporar |
| Informe técnico | Leandro | Pendiente de incorporar |
| Datos experimentales | Equipo | Pendientes |
| Gráficas y resultados | Equipo | Pendientes |
| Presentación | Equipo | Pendiente |

---

## 12. Evidencias del desarrollo

Se incorporarán en la carpeta evidencias/:

- Fotografías de los materiales adquiridos.
- Fotografías de la soldadura.
- Fotografías del ensamblaje.
- Capturas de Arduino IDE.
- Capturas de errores GLIBC.
- Capturas de permisos del puerto serial.
- Capturas de la programación exitosa.
- Capturas del Monitor Serial.
- Capturas del diseño en Wokwi.
- Capturas de la colaboración en GitHub.
- Fotografías de los experimentos.
- Gráficas generadas a partir de datos reales.

---

## 13. Plantilla de nuevos registros

| Campo | Información |
|---|---|
| Fecha | |
| Hora | |
| Responsable | |
| Actividad | |
| Objetivo | |
| Procedimiento | |
| Problema encontrado | |
| Solución implementada | |
| Resultado obtenido | |
| Evidencia | |
| Siguiente actividad | |

---

## 14. Observación final

La bitácora constituye un documento de actualización
continua y deberá reflejar el avance real del equipo.

Las actividades pendientes se actualizarán después de
su ejecución y comprobación experimental.

## Registro de avance técnico — 26/11/2026

**Responsable:** Adrian Paul Cedeño Guerrero.

**Objetivo:** Implementar, organizar y verificar
la versión preliminar del código del proyecto.

| Actividad | Resultado | Estado |
|---|---|---|
| Configuración de Git en Windows | Identidad del colaborador configurada | Completado |
| Clonación del repositorio | Repositorio disponible localmente | Completado |
| Permisos de colaboración | Acceso de escritura autorizado por Nikolai | Completado |
| Organización del repositorio | Carpetas de trabajo creadas | Completado |
| Documentación inicial | README y bitácora actualizados | Completado |
| Desarrollo del firmware | Tres programas C++ | Completado |
| Desarrollo del software | Cuatro programas Python | Completado |
| Instalación de dependencias | NumPy, Pandas, PySerial y Matplotlib | Completado |
| Instalación de Arduino IDE | Versión 2.3.11 | Completado |
| Configuración del ESP32 | Espressif 3.3.13 | Completado |
| Instalación de bibliotecas Adafruit | Dependencias instaladas | Completado |
| Compilación del firmware | Tres programas sin errores | Completado |
| Verificación de Python | Cuatro programas sin errores de sintaxis | Completado |
| Prueba matemática | Euler y trapecios con aceleración constante | Completado |
| Configuración de .gitignore | Exclusión de archivos temporales | Completado |
| Guía de ejecución | Documentación para los integrantes | Completado |
| Publicación de la versión preliminar | Archivos preparados localmente | Pendiente |
| Validación del prototipo | Confirmación de componentes y conexiones | Pendiente |

### Resultados de compilación

| Programa | Flash utilizada | RAM global utilizada |
|---|---:|---:|
| 00_Prueba_USB.ino | 276901 bytes (21%) | 22180 bytes (6%) |
| 01_Escaner_I2C.ino | 302605 bytes (23%) | 23564 bytes (7%) |
| 02_Registro_Sensores.ino | 316213 bytes (24%) | 23844 bytes (7%) |

### Verificación de los métodos numéricos

Se realizó una prueba matemática con aceleración
constante de 2 m/s² y velocidad inicial cero.

- Tiempo: [0, 1, 2, 3] segundos.
- Euler: [0, 2, 4, 6] m/s.
- Trapecios: [0, 2, 4, 6] m/s.

Ambos métodos reprodujeron la solución esperada
para el caso evaluado.

Esta prueba fue realizada con valores teóricos,
no con mediciones experimentales del prototipo.

### Dificultades y soluciones

- Error 403 al publicar en GitHub:
  solucionado mediante la autorización del colaborador.

- Error de descarga del paquete ESP32 4.0.0:
  solucionado instalando la versión 3.3.13.

- Archivo del escáner I2C inicialmente vacío:
  solucionado guardando correctamente el código
  desde Visual Studio Code.

## 26/11/2026 — Integración, documentación y validación del prototipo

### Participación de los integrantes

#### Felipe Jeremias Aramendiz Collaguazo
- Ensamblaje físico del prototipo de navegación inercial.
- Identificación y confirmación de los componentes electrónicos disponibles.
- Preparación de las conexiones entre el ESP32, los sensores y el módulo de almacenamiento.
- Coordinación con el equipo de programación para compatibilizar las conexiones físicas con el firmware.

#### Leandro David Castro Paredes
- Elaboración y organización del informe técnico del proyecto.
- Desarrollo de la documentación correspondiente al sistema electrónico.
- Participación en el diseño del diagrama de conexiones.
- Organización de la metodología experimental y de las evidencias necesarias para el informe.
- Documentación de las limitaciones del prototipo y de las pruebas pendientes.

#### Adrian Paul Cedeño Guerrero
- Desarrollo y compilación del firmware del ESP32.
- Verificación de los programas de procesamiento de datos en Python.
- Publicación del código fuente y documentación en GitHub.
- Elaboración del circuito virtual preliminar en Wokwi.
- Diagnóstico de errores de comunicación serial.
- Carga exitosa del programa de escaneo I2C al ESP32 físico.

#### Nikolai Gabriel Ortega Chugchilan
- Participación en el desarrollo del software de navegación inercial.
- Organización de la estructura del proyecto y del repositorio.
- Coordinación de las actividades técnicas del equipo.
- Desarrollo de la metodología de procesamiento e integración numérica.
- Planificación de las etapas de integración entre hardware y software.

### Avances técnicos

- Compilación exitosa de los tres programas del ESP32.
- Verificación de sintaxis de los cuatro programas de Python.
- Prueba matemática preliminar de los métodos de Euler y trapecios.
- Publicación de los archivos del proyecto en GitHub.
- Construcción preliminar del circuito virtual en Wokwi.
- Arranque exitoso del ESP32 virtual.
- Carga y verificación exitosa del escáner I2C en el ESP32 físico mediante el puerto COM6.

### Dificultades encontradas

- Error inicial de sincronización durante la carga del firmware.
- Diferencias entre los identificadores de pines de las placas virtuales.
- Falta de disponibilidad del BMP280 como componente estándar en Wokwi.
- Integración física de los componentes todavía en desarrollo.

### Soluciones aplicadas

- Diagnóstico de la comunicación USB y serial.
- Corrección de los identificadores de los GPIO en el diagrama virtual.
- Utilización provisional del BMP180 como representación del sensor de presión en Wokwi.
- Carga exitosa del firmware de escaneo I2C, con verificación de los datos escritos en la memoria del ESP32.

### Actividades pendientes y responsables

| Actividad | Responsables |
| --- | --- |
| Finalización del ensamblaje físico | Felipe y Adrian |
| Verificación de conexiones eléctricas | Felipe y Nikolai |
| Diagrama electrónico definitivo | Leandro y Felipe |
| Validación y calibración de sensores | Adrian y Nikolai |
| Documentación de resultados experimentales | Leandro y Adrian |
| Análisis de errores numéricos | Nikolai y Leandro |
| Realización de pruebas experimentales | Todos los integrantes |
| Revisión final del informe y repositorio | Todos l