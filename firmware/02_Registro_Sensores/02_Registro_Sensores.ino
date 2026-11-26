
// =====================================================
// PROYECTO A - NAVEGACION INERCIAL
// Escuela Politecnica Nacional
// Asignatura: Metodos Numericos
//
// Desarrollo: Nikolai Ortega y Adrian Cedeno
//
// Etapa 03: Adquisicion de datos experimentales
//
// Hardware previsto:
// ESP32 + MPU6050 + BMP280 + pulsador.
//
// Frecuencia objetivo: 100 Hz.
// Comunicacion: USB Serial.
// Formato de salida: CSV.
//
// Estado: pendiente de validacion experimental.
// =====================================================

#include <Arduino.h>
#include <Wire.h>
#include <Adafruit_MPU6050.h>
#include <Adafruit_BMP280.h>
#include <Adafruit_Sensor.h>
#include "esp_timer.h"

// Pines del ESP32.
const int SDA_PIN = 21;
const int SCL_PIN = 22;
const int BOTON_PIN = 27;

// Configuracion temporal.
const uint32_t FRECUENCIA_HZ = 100;
const uint32_t INTERVALO_US = 1000000 / FRECUENCIA_HZ;

// Objetos de los sensores.
Adafruit_MPU6050 mpu;
Adafruit_BMP280 bmp;

// Estado de los sensores.
bool mpuDisponible = false;
bool bmpDisponible = false;

// Variables temporales.
int64_t siguienteMuestra = 0;
uint32_t numeroMuestra = 0;

// Variables del pulsador.
bool estadoAnterior = HIGH;
bool estadoEstable = HIGH;
int64_t ultimoCambio = 0;

// Mediciones barometricas.
float presion = NAN;
float temperatura = NAN;

int64_t ultimaLecturaBMP = 0;

// =====================================================
// CONFIGURACION INICIAL
// =====================================================

void setup() {

  Serial.begin(921600);

  delay(2000);

  Wire.begin(SDA_PIN, SCL_PIN);
  Wire.setClock(400000);

  pinMode(BOTON_PIN, INPUT_PULLUP);

  // Detectar el sensor inercial.
  mpuDisponible = mpu.begin(0x68);

  if (!mpuDisponible) {
    mpuDisponible = mpu.begin(0x69);
  }

  if (mpuDisponible) {

    mpu.setAccelerometerRange(MPU6050_RANGE_2_G);

    mpu.setGyroRange(MPU6050_RANGE_250_DEG);

    mpu.setFilterBandwidth(MPU6050_BAND_44_HZ);

  }

  // Detectar el barometro.
  bmpDisponible = bmp.begin(0x76);

  if (!bmpDisponible) {
    bmpDisponible = bmp.begin(0x77);
  }

  if (bmpDisponible) {

    bmp.setSampling(
      Adafruit_BMP280::MODE_NORMAL,
      Adafruit_BMP280::SAMPLING_X1,
      Adafruit_BMP280::SAMPLING_X2,
      Adafruit_BMP280::FILTER_OFF,
      Adafruit_BMP280::STANDBY_MS_1
    );

  }

  // Metadatos del sistema.
  Serial.println("# PROYECTO A");

  Serial.print("# MPU6050: ");
  Serial.println(mpuDisponible ? "OK" : "ERROR");

  Serial.print("# BMP280: ");
  Serial.println(bmpDisponible ? "OK" : "ERROR");

  Serial.println("# FRECUENCIA_OBJETIVO_HZ: 100");

  // Encabezado CSV.
  Serial.println(
    "muestra,tiempo_us,"
    "ax,ay,az,"
    "gx,gy,gz,"
    "presion_pa,temperatura_c,"
    "evento,bmp_nuevo"
  );

  siguienteMuestra = esp_timer_get_time();
}

// =====================================================
// REGISTRO CONTINUO
// =====================================================

void loop() {

  int64_t tiempoActual = esp_timer_get_time();

  // Control del intervalo de muestreo.
  if (tiempoActual < siguienteMuestra) {

    delayMicroseconds(100);
    return;

  }

  // Evitar generar muestras ficticias cuando hay retrasos.
  if (tiempoActual - siguienteMuestra >= INTERVALO_US) {

    siguienteMuestra = tiempoActual;

  }

  siguienteMuestra += INTERVALO_US;

  // Valores iniciales: NaN significa dato no disponible.
  float ax = NAN;
  float ay = NAN;
  float az = NAN;

  float gx = NAN;
  float gy = NAN;
  float gz = NAN;

  // Lectura del MPU6050.
  if (mpuDisponible) {

    sensors_event_t aceleracion;
    sensors_event_t giro;
    sensors_event_t tempMPU;

    if (mpu.getEvent(&aceleracion, &giro, &tempMPU)) {

      // Aceleracion en m/s^2.
      ax = aceleracion.acceleration.x;
      ay = aceleracion.acceleration.y;
      az = aceleracion.acceleration.z;

      // Velocidad angular en rad/s.
      gx = giro.gyro.x;
      gy = giro.gyro.y;
      gz = giro.gyro.z;

    }

  }

  // Consultar el BMP280 aproximadamente cada 40 ms.
  // Su frecuencia de lectura es independiente de la IMU.

  int bmpNuevo = 0;

  if (bmpDisponible &&
      tiempoActual - ultimaLecturaBMP >= 40000) {

    presion = bmp.readPressure();
    temperatura = bmp.readTemperature();

    ultimaLecturaBMP = tiempoActual;

    bmpNuevo = 1;

  }

  // Lectura del pulsador con antirrebote.
  bool estadoActual = digitalRead(BOTON_PIN);

  int evento = 0;

  if (estadoActual != estadoAnterior) {

    ultimoCambio = tiempoActual;

  }

  if (tiempoActual - ultimoCambio >= 30000 &&
      estadoActual != estadoEstable) {

    estadoEstable = estadoActual;

    if (estadoEstable == LOW) {

      evento = 1;

    }

  }

  estadoAnterior = estadoActual;

  // Enviar una fila CSV por el puerto serial.
  Serial.printf(
    "%lu,%lld,"
    "%.6f,%.6f,%.6f,"
    "%.6f,%.6f,%.6f,"
    "%.2f,%.2f,%d,%d\n",

    (unsigned long)numeroMuestra,
    (long long)tiempoActual,

    ax, ay, az,

    gx, gy, gz,

    presion,
    temperatura,
    evento,
    bmpNuevo

  );

  numeroMuestra++;

}
