
# Proyecto A — Navegación Inercial

## Escuela Politécnica Nacional
**Asignatura:** Métodos Numéricos  
**Periodo:** 2026  
**Entrega:** Primer bimestre  

## 1. Descripción del proyecto

El proyecto consiste en el desarrollo de un prototipo de navegación
inercial sin GPS mediante un microcontrolador ESP32, sensores
inerciales y un barómetro.

El sistema busca adquirir datos físicos con marcas de tiempo
para posteriormente aplicar métodos numéricos que permitan
estimar la velocidad, el desplazamiento y los cambios de altura.

Se estudiará experimentalmente la influencia del ruido, el sesgo,
la calibración y la acumulación de errores durante la integración
numérica de las mediciones.

## 2. Integrantes y responsabilidades

| Integrante | Responsabilidad |
|---|---|
| Felipe Jeremias Aramendiz Collaguazo | Ensamblaje electrónico y construcción del prototipo. |
| Leandro David Castro Paredes | Informe técnico y diagrama electrónico. |
| Adrian Paul Cedeño Guerrero | Programación, GitHub, bitácora y documentación. |
| Nikolai Gabriel Ortega Chugchilan | Organización, planificación y programación. |

## 3. Objetivo general

Desarrollar un prototipo de navegación inercial basado en
sensores electrónicos y evaluar experimentalmente su precisión
mediante la aplicación de métodos numéricos.

## 4. Objetivos específicos

- Diseñar y ensamblar un circuito electrónico basado en ESP32.
- Registrar datos crudos de aceleración, giro y presión.
- Incorporar marcas temporales a las mediciones.
- Evaluar la frecuencia real de adquisición.
- Caracterizar el ruido y sesgo de los sensores.
- Realizar la calibración del acelerómetro.
- Implementar los métodos numéricos de Euler y trapecios.
- Estimar velocidad, desplazamiento y altura.
- Cuantificar los errores experimentales.
- Documentar el proceso de desarrollo.

## 5. Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| ESP32 | Adquisición de datos |
| C++ | Desarrollo del firmware |
| Arduino IDE | Compilación y programación |
| Python | Procesamiento numérico |
| NumPy | Operaciones matemáticas |
| Pandas | Manipulación de datos |
| Matplotlib | Visualización de resultados |
| Wokwi | Diseño y simulación electrónica |
| Visual Studio Code | Desarrollo de software |
| Git | Control de versiones |
| GitHub | Colaboración y documentación |

## 6. Arquitectura del sistema

```mermaid
flowchart TD
    A[Sensores inerciales] --> C[ESP32]
    B[Barómetro BMP280] --> C
    P[Pulsador de eventos] --> C
    C --> D[Registro de datos crudos]
    D --> E[Archivo CSV]
    E --> F[Procesamiento en Python]
    F --> G[Calibración]
    G --> H[Método de Euler]
    G --> I[Método de trapecios]
    H --> J[Análisis de resultados]
    I --> J
    J --> K[Gráficas e informe técnico]
```

## 7. Estructura del repositorio

| Carpeta | Contenido |
|---|---|
| firmware/ | Código fuente del ESP32 |
| hardware/ | Diagramas y conexiones electrónicas |
| software/ | Programas de procesamiento numérico |
| datos/ | Mediciones experimentales |
| resultados/ | Gráficas y análisis de errores |
| bitacora/ | Historial de desarrollo |
| evidencias/ | Fotografías y capturas |
| informe/ | Documentación técnica |
| presentacion/ | Material de exposición |

## 8. Estado del desarrollo

- [x] Selección del proyecto.
- [x] Planificación inicial.
- [x] Investigación de materiales.
- [x] Distribución de responsabilidades.
- [x] Configuración del entorno de desarrollo.
- [x] Primera programación del ESP32.
- [x] Creación del repositorio GitHub.
- [x] Incorporación de colaboradores.
- [x] Elaboración inicial de la bitácora.
- [ ] Validación del ensamblaje electrónico.
- [ ] Adquisición de datos experimentales.
- [ ] Calibración de sensores.
- [ ] Validación del procesamiento numérico.
- [ ] Pruebas en ascensor.
- [ ] Finalización del informe.
- [ ] Preparación final de la exposición.

## 9. Bitácora

El registro cronológico de las actividades, decisiones técnicas,
problemas encontrados y soluciones implementadas se encuentra en:

[Bitácora del proyecto](bitacora/BITACORA.md)

## 10. Consideraciones

Los resultados experimentales deben estar respaldados por
mediciones reales y procedimientos reproducibles.

El desarrollo del proyecto se realiza de manera colaborativa,
registrando las contribuciones individuales mediante Git y GitHub.
