#include <WiFi.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>
#include <Adafruit_NeoPixel.h>

#define PINO_LED 13
#define NUM_LEDS 1

// Credenciais padrão do simulador Wokwi
const char* SSID = "Wokwi-GUEST";
const char* PASSWORD = "";

// Link direto para o teu ficheiro no GitHub
const char* URL_JSON = "https://raw.githubusercontent.com/FranciscoMoroni/nautia/main/data/estado_praias.json";
const char* PRAIA_ALVO = "magoito";

Adafruit_NeoPixel fita(NUM_LEDS, PINO_LED, NEO_GRB + NEO_KHZ800);

void definirCor(int r, int g, int b) {
  for (int i = 0; i < NUM_LEDS; i++) {
    fita.setPixelColor(i, fita.Color(r, g, b));
  }
  fita.show();
}

void atualizarEstadoPraia() {
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("Sem ligacao Wi-Fi. A tentar religar...");
    WiFi.reconnect();
    definirCor(0, 0, 255);
    return;
  }

  for (int tentativa = 1; tentativa <= 3; tentativa++) {
    HTTPClient http;
    http.setTimeout(10000); // Espera no máximo 10 segundos
    http.begin(URL_JSON);
    
    int httpCode = http.GET();

    if (httpCode == 200) {
      String payload = http.getString();
      JsonDocument doc;
      DeserializationError erro = deserializeJson(doc, payload);

      if (!erro) {
        JsonObject praia = doc["praias"][PRAIA_ALVO];
        const char* nome = praia["nome"];
        const char* nivel = praia["nivel"];
        int r = praia["rgb"][0];
        int g = praia["rgb"][1];
        int b = praia["rgb"][2];

        Serial.print("Atualizado -> ");
        Serial.print(nome);
        Serial.print(" | Bandeira: ");
        Serial.println(nivel);

        definirCor(r, g, b);
        http.end();
        return; // Sucesso! Sai da função imediatamente
      } else {
        Serial.println("Erro ao interpretar JSON.");
      }
    } else {
      Serial.print("Tentativa ");
      Serial.print(tentativa);
      Serial.print("/3 falhou (Erro HTTP: ");
      Serial.print(httpCode);
      Serial.println(")");
    }

    http.end();
    delay(2000); // Espera 2 segundos antes de tentar outra vez
  }

  // Só chega aqui se falhar 3 vezes seguidas
  Serial.println("Falha persistente ao descarregar JSON.");
  definirCor(0, 0, 255); // Azul = erro real de ligação
}

void setup() {
  Serial.begin(115200);
  fita.begin();
  fita.setBrightness(200);
  definirCor(255, 255, 255); // Branco ao iniciar

  Serial.print("A ligar ao Wi-Fi");
  WiFi.begin(SSID, PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(300);
    Serial.print(".");
  }
  Serial.println("\nWi-Fi ligado!");

  atualizarEstadoPraia();
}

void loop() {
  delay(60000);
  atualizarEstadoPraia();
}