#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// Endereco I2C, colunas e linhas
LiquidCrystal_I2C lcd(0x27, 16, 2);

// Configuracoes
const unsigned long TIMEOUT = 10000; // 10 segundos

unsigned long ultimaComunicacao = 0;

bool displayLigado = true;

// ==============================
// CONFIGURACAO INICIAL
// ==============================

void setup() {

    Serial.begin(9600);
    Serial.setTimeout(100);

    Wire.begin();

    lcd.init();
    lcd.backlight();

    lcd.setCursor(0, 0);
    lcd.print("Monitor PC");

    lcd.setCursor(0, 1);
    lcd.print("Aguardando PC...");

    ultimaComunicacao = millis();
}

// ==============================
// ESCREVER NO DISPLAY
// ==============================

void escreverLinha(int linha, String texto) {

    lcd.setCursor(0, linha);

    for (int i = 0; i < 16; i++) {

        if (i >= texto.length()) {
            lcd.print(' ');
        }
        else if (texto[i] == '~') {
            lcd.write(byte(223));
        }
        else {
            lcd.print(texto[i]);
        }
    }
}

// ==============================
// LIGAR DISPLAY
// ==============================

void ligarDisplay() {

    if (!displayLigado) {

        lcd.display();
        lcd.backlight();

        displayLigado = true;
    }
}

// ==============================
// DESLIGAR DISPLAY
// ==============================

void desligarDisplay() {

    if (displayLigado) {

        lcd.clear();
        lcd.noBacklight();
        lcd.noDisplay();

        displayLigado = false;
    }
}

// ==============================
// PROGRAMA PRINCIPAL
// ==============================

void loop() {

    if (Serial.available() > 0) {

        String dados = Serial.readStringUntil('\n');

        int separador = dados.indexOf('|');

        if (separador != -1 && dados.length() == 33) {

            ultimaComunicacao = millis();

            ligarDisplay();

            String linha1 = dados.substring(0, separador);
            String linha2 = dados.substring(separador + 1);

            escreverLinha(0, linha1);
            escreverLinha(1, linha2);
        }
    }

    // Verifica se o computador parou de enviar dados
    if (millis() - ultimaComunicacao >= TIMEOUT) {

        desligarDisplay();
    }
}