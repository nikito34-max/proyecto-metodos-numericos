
// =====================================================
// PROYECTO A - NAVEGACION INERCIAL
// Escuela Politecnica Nacional
// Asignatura: Metodos Numericos
//
// Etapa 02: Escaner de dispositivos I2C
//
// Objetivo:
// Detectar los sensores conectados al ESP32.
//
// Estado: pendiente de validacion en hardware fisico.
// =====================================================

#include <Arduino.h>
#include <Wire.h>

// Pines de comunicacion I2C.
const int SDA_PIN = 21;
const int SCL_PIN = 22;

void setup() {

  // Inicializar la comunicacion serial.
  Serial.begin(115200);

  // Inicializar el protocolo I2C.
  Wire.begin(SDA_PIN, SCL_PIN);

  // Configurar frecuencia del bus I2C.
  Wire.setClock(100000);

  delay(1000);

  Serial.println("=========================");
  Serial.println("PROYECTO A");
  Serial.println("ESCANER I2C");
  Serial.println("=========================");
}

void loop() {

  int dispositivos = 0;

  Serial.println("Buscando dispositivos I2C...");

  // Recorrer las direcciones disponibles.
  for (uint8_t direccion = 1;
       direccion < 127;
       direccion++) {

    Wire.beginTransmission(direccion);

    uint8_t error = Wire.endTransmission();

    if (error == 0) {

      Serial.print("Dispositivo detectado: 0x");

      if (direccion < 16) {
        Serial.print("0");
      }

      Serial.println(direccion, HEX);

      dispositivos++;
    }
  }

  if (dispositivos == 0) {

    Serial.println("No se encontraron dispositivos.");
    Serial.println("Revisar conexiones y alimentacion.");

  } else {

    Serial.print("Total de dispositivos: ");
    Serial.println(dispositivos);
  }

  Serial.println("-------------------------");

  delay(3000);
}
