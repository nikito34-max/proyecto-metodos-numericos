
// =====================================================
// PROYECTO A - NAVEGACION INERCIAL
// Escuela Politecnica Nacional
// Asignatura: Metodos Numericos
//
// Etapa 01: Prueba inicial del ESP32
//
// Objetivo:
// Verificar el funcionamiento del microcontrolador,
// la comunicacion serial y las marcas temporales.
//
// Estado: probado exitosamente en hardware fisico.
// =====================================================

void setup() {

  // Inicializar la comunicacion serial.
  Serial.begin(115200);

  // Esperar la estabilizacion del sistema.
  delay(1000);

  // Mostrar mensaje de inicio.
  Serial.println("=========================");
  Serial.println("PROYECTO A");
  Serial.println("NAVEGACION INERCIAL");
  Serial.println("ESP32 INICIADO");
  Serial.println("=========================");
}

void loop() {

  // Obtener el tiempo desde el inicio del programa.
  Serial.print("Tiempo: ");
  Serial.print(millis());
  Serial.println(" milisegundos");

  // Esperar un segundo antes del siguiente registro.
  delay(1000);
}
