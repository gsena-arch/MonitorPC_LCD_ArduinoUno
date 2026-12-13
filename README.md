# MonitorPC — Monitoramento de Hardware com Arduino

## 1. Sobre o projeto

O MonitorPC é um sistema de monitoramento de hardware desenvolvido utilizando Python, C++ e Arduino, com o objetivo de apresentar informações do computador em tempo real através de um display LCD 16x2 com comunicação I2C.

O sistema realiza a coleta de informações do Windows e dos sensores internos do computador, transmitindo os dados ao Arduino por meio da comunicação serial USB. A aplicação pode ser empacotada como executável, funcionar em segundo plano e iniciar automaticamente no login do Windows. O firmware apaga o LCD quando a comunicação é interrompida.

## 2. Funcionalidades

- Exibição do horário e da data do Windows.
- Monitoramento do uso da CPU e da GPU e de suas temperaturas, quando disponíveis.
- Alternância automática entre três telas do LCD.
- Comunicação serial USB a 9600 baud.
- Detecção automática da porta COM e configuração manual opcional.
- Reconexão automática do Arduino após falha de comunicação.
- Localização e tentativa de inicialização do LibreHardwareMonitor sem solicitar elevação pelo MonitorPC.
- Identificação, validação e seleção de sensores alternativos.
- Reconexão com a interface WMI quando indisponível.
- Execução em segundo plano por meio de `MonitorPC.exe`.
- Inicialização automática no login do usuário, sem instalação administrativa.
- Registro de erros e eventos em logs rotativos.
- Proteção contra instâncias duplicadas na mesma sessão do Windows.
- Desligamento automático do LCD após 10 segundos sem dados válidos e reativação ao receber novas informações.

## 3. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Coleta, processamento e transmissão dos dados. |
| C++ | Programação do microcontrolador. |
| Arduino | Recepção dos dados e controle do display. |
| LibreHardwareMonitor | Monitoramento dos sensores internos do computador. |
| WMI | Comunicação com os recursos de gerenciamento do Windows. |
| I2C | Comunicação entre o Arduino e o display LCD. |
| Serial USB | Comunicação entre o computador e o Arduino. |
| VS Code | Ambiente de desenvolvimento Python. |
| Arduino IDE | Desenvolvimento e gravação do firmware. |
| Git | Versionamento do código-fonte. |
| PyInstaller | Geração do executável Windows sem console. |
| Windows Batch e PowerShell | Instalação por usuário e configuração de inicialização. |

## 4. Arquitetura do sistema

O sistema é dividido em quatro camadas principais.

### 4.1. Camada de coleta

Responsável por obter as informações do computador através do sistema operacional Windows e do LibreHardwareMonitor.

### 4.2. Camada de processamento

Responsável por organizar, formatar, validar e atualizar as informações coletadas utilizando Python.

### 4.3. Camada de comunicação

Responsável pela transmissão dos dados entre o computador e o microcontrolador utilizando comunicação serial USB.

### 4.4. Camada de apresentação

Responsável por apresentar as informações recebidas no display LCD 16x2 utilizando Arduino e comunicação I2C.

## 5. Estrutura do projeto

```text
MonitorPC_LCD_ArduinoUno/
├── arduino/
│   └── monitor/
│       └── monitor.ino
├── .venv/                        # Gerado automaticamente
├── build/                        # Gerado pelo PyInstaller
├── dist/
│   └── MonitorPC.exe             # Gerado no Windows
├── monitor.py
├── requirements.txt
├── gerar_exe.bat
├── instalar_inicializacao.bat
├── desativar_inicializacao.bat
├── MonitorPC.spec                # Gerado pelo PyInstaller
├── .gitignore
└── README.md
```

A estrutura representa a organização recomendada para a versão atual; os arquivos `.ps1` da versão anterior não são mais necessários.

| Arquivo | Responsabilidade |
|---|---|
| `monitor.py` | Coleta, validação, transmissão, reconexão e registro de eventos. |
| `monitor.ino` | Firmware do LCD e controle de inatividade. |
| `requirements.txt` | Dependências de execução e compilação. |
| `gerar_exe.bat` | Criação do ambiente virtual, instalação das dependências e compilação. |
| `instalar_inicializacao.bat` | Cópia do executável, criação do atalho de login e início do monitoramento. |
| `desativar_inicializacao.bat` | Remoção do atalho e encerramento do executável instalado. |
| `.gitignore` | Exclusão dos arquivos gerados e locais do versionamento. |
| `README.md` | Documentação técnica do projeto. |

Arquivos locais da aplicação:

```text
%LOCALAPPDATA%/MonitorPC/
├── MonitorPC.exe
├── monitor.log
├── monitor.log.1                 # Quando houver rotação
├── monitor.log.2                 # Quando houver rotação
├── porta.txt                     # Opcional
└── lhm.txt                       # Opcional
```

## 6. Requisitos de hardware

- Arduino Uno ou microcontrolador compatível.
- Display LCD 16x2.
- Módulo de comunicação I2C para LCD.
- Cabo USB de dados.
- Jumpers.
- Computador com sistema operacional Windows.

Não é necessário utilizar sensores externos de temperatura, módulo RTC ou conexão Wi-Fi.

## 7. Conexões físicas

### Arduino Uno

| Pino do LCD I2C | Pino do Arduino |
|---|---|
| VCC | 5V |
| GND | GND |
| SDA | A4 |
| SCL | A5 |

### ESP8266 NodeMCU — alternativa

| Pino do LCD I2C | Pino do ESP8266 |
|---|---|
| SDA | D2 — GPIO4 |
| SCL | D1 — GPIO5 |
| GND | GND |
| VCC | Conforme a especificação do módulo |

**Atenção:** o ESP8266 utiliza lógica de 3,3 V. Utilize um conversor de nível lógico quando necessário para conectar módulos I2C alimentados em 5 V.

## 8. Requisitos de software

- Windows 10 ou Windows 11.
- Python 3.11 ou superior, em versão compatível com as dependências, para desenvolvimento e compilação.
- Arduino IDE e biblioteca LiquidCrystal I2C para gravação do firmware.
- LibreHardwareMonitor em uma distribuição que disponibilize a interface WMI; a distribuição `LibreHardwareMonitor-net472` foi utilizada durante o desenvolvimento.
- Driver USB-serial compatível com o microcontrolador.
- Visual Studio Code (opcional, para desenvolvimento).
- Acesso à internet durante a instalação das dependências.

Após a compilação, o `MonitorPC.exe` não precisa de uma instalação separada do Python ou do `.venv`. O LibreHardwareMonitor e os drivers continuam sendo necessários para as respectivas funcionalidades.

Links oficiais:

- Python: https://www.python.org/downloads/
- VS Code: https://code.visualstudio.com/
- Arduino IDE: https://www.arduino.cc/en/software/
- LibreHardwareMonitor: https://github.com/LibreHardwareMonitor/LibreHardwareMonitor/releases
- PyInstaller: https://pyinstaller.org/

## 9. Dependências Python

Conteúdo de `requirements.txt`:

```txt
pyserial
psutil
wmi
pywin32
pyinstaller
```

| Biblioteca | Responsabilidade |
|---|---|
| `pyserial` | Comunicação serial e enumeração de portas COM. |
| `psutil` | Utilização da CPU e identificação de processos em execução. |
| `wmi` | Consulta dos sensores do LibreHardwareMonitor. |
| `pywin32` | Integração com COM e APIs do Windows utilizada pelo WMI. |
| `pyinstaller` | Empacotamento do programa em um executável Windows. |

O código utiliza também `datetime`, `time`, `os`, `pathlib`, `math`, `re`, `sys`, `ctypes`, `logging`, `subprocess` e `winreg`, integrantes da biblioteca padrão do Python no Windows. Não é necessário instalá-las separadamente.

## 10. Instalação do projeto

### 10.1. Instalação automática

Execute `gerar_exe.bat` na pasta do projeto. O script cria o `.venv`, ativa o ambiente, atualiza o pip, instala as dependências e verifica o PyInstaller antes de compilar o executável.

### 10.2. Instalação manual (CMD)

```cmd
python -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --version
```

Caso a ativação seja bloqueada no PowerShell, utilize diretamente o interpretador do ambiente virtual, sem modificar a política de execução:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 10.3. Compilação do executável

```cmd
.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onefile --noconsole --name MonitorPC --hidden-import win32timezone monitor.py
```

O resultado será `dist\MonitorPC.exe`. A compilação deve ser realizada no Windows.

### 10.4. Bibliotecas do Arduino

Instale LiquidCrystal I2C pelo Gerenciador de Bibliotecas da Arduino IDE. A biblioteca Wire acompanha o ambiente Arduino.

## 11. Configuração do LibreHardwareMonitor

Extraia a distribuição compatível com WMI na pasta Downloads do usuário, mantendo o executável junto de suas DLLs e demais arquivos. O MonitorPC procura estas duas pastas, nesta ordem:

```text
Downloads/
├── LibreHardwareMonitor-net472/LibreHardwareMonitor.exe
└── LibreHardwareMonitor/LibreHardwareMonitor.exe
```

`obter_downloads()` consulta o Registro do Windows para localizar inclusive uma pasta Downloads redirecionada e utiliza `Path.home() / "Downloads"` como alternativa.

Para indicar outra localização, crie `%LOCALAPPDATA%\MonitorPC\lhm.txt` com o caminho completo do executável. Se esse arquivo existir, sua configuração prevalece sobre a busca em Downloads; um caminho incorreto deve ser corrigido ou removido.

A interface utilizada é:

```python
hardware = wmi.WMI(namespace=r"root\LibreHardwareMonitor")
```

O MonitorPC tenta reutilizar a conexão existente e, se necessário, iniciar o programa sem solicitar elevação, preferencialmente minimizado. As tentativas de inicialização são limitadas a uma a cada 60 segundos. A conexão WMI pode ser consultada nos ciclos de coleta.

**Limitação:** o LibreHardwareMonitor ou seu driver pode exigir privilégios administrativos. O MonitorPC não solicita elevação por conta própria; se o programa auxiliar não puder iniciar ou acessar sensores sem elevação, esses dados poderão ficar `N/D`. Não desative UAC ou proteções do Windows. A interface WMI precisa existir na distribuição escolhida.

## 12. Configuração da comunicação serial

```python
BAUD_RATE = 9600
INTERVALO = 5
```

A porta COM não é mais fixada no código. A função `detectar_arduino()` usa informações de descrição, fabricante, identificador de hardware e VID/PID para identificar dispositivos compatíveis, incluindo Arduino e conversores USB-serial comuns.

| Configuração | Descrição |
|---|---|
| `BAUD_RATE` | Velocidade da comunicação serial, igual à do firmware. |
| `INTERVALO` | Intervalo de coleta e alternância das telas, em segundos. |
| `porta.txt` | Configuração manual opcional da porta COM. |

Se existirem vários candidatos ou nenhum dispositivo identificável, consulte os logs e, se necessário, crie `%LOCALAPPDATA%\MonitorPC\porta.txt` com uma porta, por exemplo `COM9`. Remova o arquivo para voltar à detecção automática. Com uma porta manual, o programa espera por aquela porta específica; não muda automaticamente para outra.

Para listar as portas durante o desenvolvimento:

```cmd
.venv\Scripts\python.exe -m serial.tools.list_ports -v
```

A identificação por conversores genéricos é probabilística; não comprova que o dispositivo possui o firmware MonitorPC.

## 13. Documentação do código Python

### 13.1. Inicialização, logs e configurações

`APP_DIR` aponta para `%LOCALAPPDATA%\MonitorPC`. O `RotatingFileHandler` registra eventos em `monitor.log`, com limite de 1.000.000 bytes por arquivo e até duas cópias rotacionadas. `LogStream` redireciona `stdout` e `stderr` para o logger, permitindo diagnosticar a execução sem console.

### 13.2. `obter_downloads()` e `localizar_lhm()`

Identificam a localização da pasta Downloads e do executável do LibreHardwareMonitor, respeitando a configuração opcional `lhm.txt`.

### 13.3. `detectar_arduino()`

Enumera as portas com `serial.tools.list_ports.comports()`. Usa VID/PID e descrições para reconhecer um candidato único, ou a porta definida em `porta.txt`. Se a seleção for ambígua ou indisponível, gera `RuntimeError`, registrada pelo laço de reconexão. Não solicita entrada pelo terminal.

### 13.4. `conectar_hardware()` e `iniciar_hardware()`

Consultam o namespace WMI e verificam se há sensores. Caso não exista conexão, verificam o processo do LibreHardwareMonitor e tentam iniciá-lo sem elevação, com intervalo mínimo de 60 segundos entre tentativas de inicialização. Erros são registrados; a ausência de hardware não impede o envio de horário e uso da CPU.

### 13.5. `listar_sensores(hardware)`

Registra nome, identificador, tipo e valor dos sensores de temperatura e utilização, facilitando o diagnóstico de incompatibilidades.

### 13.6. `valor_valido(valor, tipo)`

Converte o valor para `float` e descarta valores ausentes, não numéricos ou não finitos. Para o contexto de um PC convencional, aplica os limites:

| Tipo | Faixa aceita |
|---|---|
| `Temperature` | Maior que 0 e menor ou igual a 130 °C. |
| `Load` | De 0 a 100%, inclusive. |

Uma GPU ociosa pode retornar 0% normalmente. Temperaturas inválidas não são substituídas por valores inventados.

### 13.7. `buscar_sensor(sensores, dispositivos, tipo, nomes, padroes=(), rotulo=None)`

Filtra por identificador do dispositivo e tipo, valida valores e percorre os nomes na ordem de prioridade. Quando configurado, procura padrões alternativos por expressão regular, como CCDs e núcleos de CPU, escolhendo o maior valor entre os sensores correspondentes ao primeiro padrão encontrado. Registra mudanças no sensor selecionado e retorna um inteiro arredondado ou `N/D`.

### 13.8. `obter_dados(hardware)`

```python
return cpu_uso, cpu_temp, gpu_uso, gpu_temp
```

| Variável | Origem |
|---|---|
| `cpu_uso` | `psutil.cpu_percent()` |
| `cpu_temp` | Sensores AMD/Intel via WMI, com prioridade para Tctl/Tdie ou CPU Package e alternativas de núcleo/CCD. |
| `gpu_uso` | Sensores de carga da GPU via WMI. |
| `gpu_temp` | Sensores GPU Core, temperatura ou hotspot/junction via WMI. |

Sensores de núcleo, CCD e hotspot podem medir regiões diferentes; as alternativas não são necessariamente equivalentes ao sensor principal. A origem selecionada é registrada no log. Se não houver leitura válida, o resultado é `N/D`. Se ocorrer erro durante a consulta, `monitorar()` invalida a conexão e tenta recuperá-la nos ciclos seguintes.

### 13.9. `porcentagem(valor)` e `temperatura(valor)`

Formatam valores como `25%` e `48~C`, preservando `N/D`. O símbolo `~` representa o grau Celsius durante a transmissão ASCII e é convertido pelo firmware.

### 13.10. `enviar_display(arduino, linha1, linha2)`

```python
linha1 = linha1[:16].ljust(16)
linha2 = linha2[:16].ljust(16)
mensagem = f"{linha1}|{linha2}\n"
arduino.write(mensagem.encode("ascii"))
```

Limita e preenche cada linha com 16 caracteres, monta o quadro serial e transmite 34 bytes, incluindo a quebra de linha.

### 13.11. `monitorar(porta)`

Abre a comunicação serial, aguarda a inicialização do Arduino, coleta os sensores a cada cinco segundos e envia uma tela aproximadamente a cada segundo. A data, o horário e a alternância das telas são controlados pelo programa Python. Falhas WMI são tratadas sem encerrar o monitoramento; falhas seriais retornam ao laço de reconexão.

### 13.12. `main()`

Cria um mutex local do Windows (`Local\MonitorPC_Arduino_LCD`) para evitar instâncias duplicadas na mesma sessão. Detecta a porta e chama `monitorar()`. Em falhas seriais, erros de sistema ou ausência de porta, registra o problema e tenta novamente após 10 segundos. O handle do mutex é liberado ao encerrar o laço.

## 14. Documentação do código Arduino

### 14.1. Bibliotecas e configurações

```cpp
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);
const unsigned long TIMEOUT = 10000;
unsigned long ultimaComunicacao = 0;
bool displayLigado = true;
```

| Parâmetro | Descrição |
|---|---|
| `0x27` | Endereço I2C; alguns módulos utilizam `0x3F`. |
| `16, 2` | Colunas e linhas do LCD. |
| `TIMEOUT` | Tempo de inatividade em milissegundos (10 segundos). |
| `ultimaComunicacao` | Instante da última mensagem aceita, medido com `millis()`. |
| `displayLigado` | Estado lógico do display. |

### 14.2. Firmware completo (`monitor.ino`)

```cpp
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);
const unsigned long TIMEOUT = 10000;
unsigned long ultimaComunicacao = 0;
bool displayLigado = true;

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

void escreverLinha(int linha, String texto) {
    lcd.setCursor(0, linha);
    for (int i = 0; i < 16; i++) {
        if (i >= texto.length()) {
            lcd.print(' ');
        } else if (texto[i] == '~') {
            lcd.write(byte(223));
        } else {
            lcd.print(texto[i]);
        }
    }
}

void ligarDisplay() {
    if (!displayLigado) {
        lcd.display();
        lcd.backlight();
        displayLigado = true;
    }
}

void desligarDisplay() {
    if (displayLigado) {
        lcd.clear();
        lcd.noBacklight();
        lcd.noDisplay();
        displayLigado = false;
    }
}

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
    if (millis() - ultimaComunicacao >= TIMEOUT) {
        desligarDisplay();
    }
}
```

### 14.3. `setup()`

Inicializa a comunicação serial a 9600 baud, configura o tempo de leitura serial em 100 ms, inicializa I2C e LCD e mostra a mensagem de espera.

### 14.4. `escreverLinha()`

Escreve até 16 caracteres, preenche o espaço restante e converte `~` no caractere de grau do LCD (código 223).

### 14.5. `ligarDisplay()` e `desligarDisplay()`

Controlam o conteúdo e a iluminação apenas quando o estado muda, evitando operações repetitivas. O desligamento limpa o conteúdo, apaga o backlight e desativa o display.

### 14.6. `loop()` e controle de inatividade

Lê a mensagem até `\n`, verifica o comprimento de 33 caracteres e a presença de `|`, atualiza `ultimaComunicacao`, reativa o LCD e escreve as linhas. Sem mensagem aceita por 10 segundos, desliga o LCD.

O firmware identifica ausência de comunicação, não o estado elétrico do PC. Assim, o LCD também apaga se o monitoramento parar, o computador suspender ou a conexão serial for interrompida. Se a USB permanecer energizada, o Arduino continua ligado. Caso a alimentação seja cortada, ambos desligam fisicamente.

A validação atual não exige que `|` esteja exatamente na posição 16, nem confirma explicitamente que a quebra de linha foi recebida antes do timeout; endurecer esse parser é uma melhoria futura.

## 15. Protocolo de comunicação

O Python envia um quadro ASCII:

```text
LINHA_1|LINHA_2\n
```

| Elemento | Tamanho |
|---|---:|
| Primeira linha, preenchida com espaços | 16 bytes |
| Separador `|` | 1 byte |
| Segunda linha, preenchida com espaços | 16 bytes |
| Terminador `\n` | 1 byte |
| Total transmitido | 34 bytes |

Exemplo (os espaços antes do separador e do terminador fazem parte da mensagem):

```text
CPU Uso: 25%    |CPU Temp: 48~C  \n
```

O quadro sem o terminador tem 33 caracteres. O Arduino interpreta `~` como grau e atualiza o temporizador de inatividade ao aceitar o quadro. O protocolo é unidirecional: não possui confirmação de recebimento nem identificação exclusiva do firmware.

## 16. Interface do display

### Tela 1 — Data e horário

```text
+----------------+
|Hora: 19:19:05  |
|Data: 13/12/2026|
+----------------+
```

### Tela 2 — Processador

```text
+----------------+
|CPU Uso: 25%    |
|CPU Temp: 48°C  |
+----------------+
```

### Tela 3 — Placa de vídeo

```text
+----------------+
|GPU Uso: 67%    |
|GPU Temp: 58°C  |
+----------------+
```

Os valores apresentados são ilustrativos. Quando não há sensor válido, o LCD exibe `N/D`. Após 10 segundos sem mensagens aceitas, o conteúdo e a iluminação são desligados; a próxima mensagem aceita reativa o LCD.

## 17. Intervalos de atualização

| Informação | Intervalo aproximado |
|---|---|
| Horário | 1 segundo |
| Data | 1 segundo |
| Utilização da CPU | 5 segundos |
| Temperatura da CPU | 5 segundos |
| Utilização da GPU | 5 segundos |
| Temperatura da GPU | 5 segundos |
| Alternância das telas | 5 segundos |
| Ciclo completo | 15 segundos |
| Envio de quadro serial | Aproximadamente 1 segundo |
| Desligamento do LCD sem mensagens | 10 segundos |
| Nova tentativa de conexão serial após falha | 10 segundos |
| Intervalo mínimo entre tentativas de iniciar o LHM | 60 segundos |

O horário é consultado continuamente, mas permanece visível apenas durante a tela de relógio.

Os intervalos podem sofrer pequenas variações conforme o tempo de processamento e de comunicação.

## 18. Execução do sistema

1. Conecte o LCD ao Arduino e carregue o firmware na Arduino IDE.
2. Feche o Monitor Serial para liberar a porta COM.
3. Extraia o LibreHardwareMonitor compatível conforme a seção 11.
4. Execute `gerar_exe.bat` para criar `dist\MonitorPC.exe`.
5. Execute o binário diretamente ou utilize `instalar_inicializacao.bat` para instalá-lo e configurar a inicialização automática.

Para executar pelo código-fonte durante o desenvolvimento:

```cmd
.venv\Scripts\python.exe monitor.py
```

Na versão em segundo plano, inclusive quando iniciada pelo Python, as mensagens são redirecionadas ao log. Para acompanhar os eventos:

```powershell
Get-Content "$env:LOCALAPPDATA\MonitorPC\monitor.log" -Tail 30 -Wait
```

Exemplo ilustrativo de mensagens:

```text
MonitorPC iniciado em segundo plano.
Arduino conectado na porta COM5!
LibreHardwareMonitor conectado!
CPU Temp: nenhum sensor valido encontrado.
```

O log não registra necessariamente cada tela enviada; registra eventos, diagnósticos de sensores e erros.

## 19. Inicialização automática com Windows

### 19.1. Instalação por usuário

Execute `instalar_inicializacao.bat` normalmente, sem escolher “Executar como administrador”. O script verifica `dist\MonitorPC.exe`, encerra a instância instalada se estiver em execução, copia o executável para `%LOCALAPPDATA%\MonitorPC\MonitorPC.exe`, cria o atalho `MonitorPC.lnk` na pasta de inicialização do usuário e inicia o programa.

O `.bat` corrigido usa comandos diretos do PowerShell, sem carregar arquivos `.ps1` e sem alterar a política de execução do sistema. O MonitorPC não solicita elevação; políticas corporativas ou requisitos do LibreHardwareMonitor podem limitar seu funcionamento.

### 19.2. Verificação da inicialização

Pressione `Win + R` e execute:

```text
shell:startup
```

O atalho deve apontar para o executável instalado. A inicialização acontece **após o login do usuário**, não antes da tela de login. O executável não abre janela de console; o LibreHardwareMonitor pode exibir sua própria janela.

### 19.3. Desativação

Execute `desativar_inicializacao.bat` normalmente. O script remove o atalho e encerra a instância instalada, preservando executável, configurações e logs. Instalações anteriores que usaram tarefas agendadas administrativas devem ser removidas separadamente e podem exigir autorização uma única vez.

## 20. Tratamento de erros

| Erro ou sintoma | Possível causa | Solução |
|---|---|---|
| `No module named PyInstaller` | Dependência ausente no `.venv`. | Execute `gerar_exe.bat` atualizado ou instale `pyinstaller` no ambiente virtual. |
| Script `.ps1` não assinado | Política de execução do PowerShell. | Utilize os `.bat` corrigidos que não carregam `.ps1`. |
| `0x8004100e` | Namespace WMI indisponível. | Verifique se o LHM está em execução e se a distribuição suporta WMI. |
| `0x80041003` | Permissão insuficiente. | Verifique as permissões necessárias ao LHM e aos sensores. |
| LHM não encontrado | Pasta ou configuração incorreta. | Confira Downloads e `lhm.txt`. |
| CPU Temp: `N/D` | Sensor inválido, ausente ou driver indisponível. | Compare os sensores no LHM e consulte o log. |
| GPU: `0%` | GPU ociosa ou sensor de carga selecionado. | Compare durante uma carga gráfica; zero pode ser normal. |
| Arduino ausente ou ambíguo | Porta não encontrada ou vários candidatos. | Confira USB, drivers, log e `porta.txt`. |
| Access denied / porta ocupada | Outro processo utiliza a porta serial. | Feche o Monitor Serial e outras instâncias. |
| Semaphore timeout 121 | Falha de comunicação. | Confira cabo, porta, alimentação e drivers. |
| `LiquidCrystal_I2C.h not found` | Biblioteca ausente. | Instale LiquidCrystal I2C na Arduino IDE. |
| LCD apaga após 10 segundos | Ausência de mensagens aceitas. | Verifique se o MonitorPC está ativo e conectado. |
| LCD sem conteúdo desde o início | Endereço, contraste ou alimentação incorretos. | Confira o endereço I2C e as conexões. |

Diagnóstico dos sensores (PowerShell):

```powershell
Get-CimInstance -Namespace "root\LibreHardwareMonitor" -ClassName Sensor |
    Where-Object { $_.SensorType -eq "Temperature" } |
    Format-Table Name, Value, Identifier -AutoSize
```

Se o próprio LibreHardwareMonitor não fornecer uma temperatura válida da CPU, o MonitorPC não conseguirá recuperá-la via WMI. Não trate `N/D` como zero nem substitua por uma estimativa.

## 21. Requisitos não funcionais

### Desempenho

O sistema deve apresentar baixo consumo de recursos computacionais e realizar a coleta periódica das informações.

### Usabilidade

As informações devem ser apresentadas de maneira simples, legível e organizada.

### Manutenibilidade

O código deve ser dividido em funções com responsabilidades específicas, facilitando futuras alterações.

### Compatibilidade

O sistema deve permitir a integração com diferentes processadores e placas de vídeo, conforme os sensores disponibilizados pelo LibreHardwareMonitor.

### Confiabilidade

Falhas na leitura dos sensores devem ser tratadas, evitando o encerramento desnecessário do monitoramento.

### Segurança

O MonitorPC opera com privilégios do usuário e não solicita elevação; componentes externos podem precisar de autorização própria. A coleta e a comunicação serial são locais, sem transmissão de dados para serviços externos.

## 22. Limitações atuais

- Dependência do Windows, do LibreHardwareMonitor compatível com WMI e dos drivers necessários.
- A temperatura da CPU ainda não foi obtida de forma válida no computador utilizado durante o desenvolvimento.
- Alguns sensores podem exigir privilégios administrativos, incompatíveis com a operação totalmente sem elevação.
- Identificação automática por VID/PID e descrições não garante reconhecimento exclusivo do Arduino; pode exigir `porta.txt`.
- Inicialização automática ocorre apenas no login do usuário, não como serviço do sistema.
- O Arduino depende do PC para coletar informações; o firmware não acessa diretamente os sensores do computador.
- O desligamento por timeout apaga o LCD, mas não interrompe a alimentação do Arduino.
- Ainda não há interface gráfica, seleção explícita de múltiplas GPUs ou instalador MSI.
- Empacotamento e scripts precisam de validação em Windows; não há garantia de compatibilidade universal de sensores.

## 23. Melhorias futuras

### Implementado no código atual (validação prática ainda necessária onde indicada)

- [x] Detecção automática da porta serial e configuração manual opcional.
- [x] Reconexão automática do Arduino e da interface WMI.
- [x] Validação de sensores e seleção de alternativas.
- [x] Registro de eventos em logs rotativos.
- [x] Empacotamento com PyInstaller e execução sem console.
- [x] Scripts de instalação e inicialização por usuário, sem elevação solicitada pelo MonitorPC.
- [x] Desligamento e reativação do LCD por inatividade serial.

### Planejado

- [ ] Resolver e validar a temperatura da CPU no hardware utilizado.
- [ ] Monitorar memória RAM, VRAM, consumo energético e ventoinhas.
- [ ] Suporte a múltiplas GPUs e identificação mais precisa do firmware pela serial.
- [ ] Configuração centralizada em JSON e interface gráfica.
- [ ] Validação mais rigorosa do quadro serial e do terminador.
- [ ] Testes unitários, de integração e pipeline CI com GitHub Actions.
- [ ] Instalador Windows independente (MSI ou equivalente).
- [ ] Suporte ao ESP32, comunicação Wi-Fi e displays OLED/TFT.

## 24. Status do projeto

**Em desenvolvimento — versão com execução em segundo plano e desligamento automático do LCD.**

Durante os testes relatados, a comunicação serial, o horário, o uso da CPU e as informações da GPU funcionaram. A temperatura da CPU permanece pendente de diagnóstico: leituras inválidas são descartadas e exibidas como `N/D` quando não há alternativa válida.

Os scripts de compilação e inicialização sem administrador foram atualizados, inclusive para evitar a execução de arquivos `.ps1`. O firmware inclui timeout de 10 segundos. A compilação final, a inicialização após reiniciar o Windows, a reconexão USB e o desligamento/reativação do LCD ainda devem ser validados no ambiente real.

## 25. Autor

**Gabriel Henrique de Matos Sena**

Estudante de Engenharia de Software.

Projeto desenvolvido para aplicação prática de conhecimentos em programação, sistemas embarcados, integração de software e hardware, monitoramento de sistemas e comunicação serial.
