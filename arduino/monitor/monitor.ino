#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// Endereco I2C, colunas e linhas
LiquidCrystal_I2C lcd(0x27, 16, 2);

// Configuracoes
const unsigned long TIMEOUT = 10000; // 10 segundos
const byte BOTAO = 2; // Botao entre D2 e GND
const unsigned long DEBOUNCE_MS = 30;

void verificarBotao() {
    static int leituraAnterior = HIGH;
    static int estadoEstavel = HIGH;
    static unsigned long ultimaMudanca = 0;
    int leitura = digitalRead(BOTAO);
    unsigned long agora = millis();

    if (leitura != leituraAnterior) {
        leituraAnterior = leitura;
        ultimaMudanca = agora;
    }
    if (leitura != estadoEstavel && agora - ultimaMudanca >= DEBOUNCE_MS) {
        estadoEstavel = leitura;
        if (estadoEstavel == LOW) {
            Serial.write('N');
        }
    }
}

unsigned long ultimaComunicacao = 0;

bool displayLigado = true;

// ==============================
// CONFIGURACAO INICIAL
// ==============================

void setup() {
    pinMode(BOTAO, INPUT_PULLUP);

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
    verificarBotao();

    // Descarte quadros interrompidos sem bloquear o botao nem o LCD.
    static char dados[34];
    static byte tamanho = 0;
    static unsigned long ultimoByte = 0;
    while (Serial.available() > 0) {
        if (millis() - ultimoByte >= 100) tamanho = 0;
        ultimoByte = millis();
        char c = Serial.read();
        if (c != '\n') {
            if (tamanho < sizeof(dados)) dados[tamanho++] = c;
            continue;
        }
        if (tamanho == 33 && dados[16] == '|') {

            ultimaComunicacao = millis();

            ligarDisplay();

            dados[16] = dados[33] = '\0';
            escreverLinha(0, dados);
            escreverLinha(1, dados + 17);
        }
        tamanho = 0;
    }

    // Verifica se o computador parou de enviar dados
    if (millis() - ultimaComunicacao >= TIMEOUT) {

        desligarDisplay();
    }
}
