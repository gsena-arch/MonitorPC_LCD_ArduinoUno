# MonitorPC — Monitoramento de Hardware com Arduino

## 1. Sobre o projeto

O MonitorPC é um sistema de monitoramento de hardware desenvolvido utilizando Python, C++ e Arduino, com o objetivo de apresentar informações do computador em tempo real através de um display LCD 16x2 com comunicação I2C.

O sistema realiza a coleta de informações do Windows e dos sensores internos do computador, transmitindo os dados ao Arduino por meio da comunicação serial USB.

## 2. Funcionalidades

- Exibição do horário do sistema operacional.
- Exibição da data atual.
- Monitoramento da utilização da CPU.
- Monitoramento da temperatura da CPU.
- Monitoramento da utilização da GPU.
- Monitoramento da temperatura da GPU.
- Alternância automática entre telas.
- Comunicação serial USB.
- Inicialização automática do LibreHardwareMonitor.
- Identificação dos sensores disponíveis.
- Tratamento de exceções.
- Tentativa de reconexão com a interface WMI quando indisponível.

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
MonitorPC/
├── arduino/
│   └── monitor/
│       └── monitor.ino
├── .venv/
├── monitor.py
├── requirements.txt
├── iniciar.bat
├── .gitignore
└── README.md
```

### Descrição dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| monitor.py | Coleta, processamento e transmissão dos dados. |
| monitor.ino | Firmware responsável pelo controle do LCD. |
| requirements.txt | Dependências do projeto Python. |
| iniciar.bat | Script de inicialização do monitoramento. |
| .gitignore | Configuração dos arquivos ignorados pelo Git. |
| README.md | Documentação do projeto. |
| .venv | Ambiente virtual Python local. |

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
- Python 3.11 ou superior.
- Visual Studio Code.
- Arduino IDE.
- LibreHardwareMonitor.
- Driver USB-serial compatível com o microcontrolador.

Links oficiais:

- Python: https://www.python.org/downloads/
- VS Code: https://code.visualstudio.com/
- Arduino IDE: https://www.arduino.cc/en/software/
- LibreHardwareMonitor: https://github.com/LibreHardwareMonitor/LibreHardwareMonitor

## 9. Dependências Python

O arquivo `requirements.txt` contém as seguintes dependências:

```txt
pyserial
psutil
wmi
pywin32
```

### Descrição das bibliotecas

| Biblioteca | Responsabilidade |
|---|---|
| pyserial | Comunicação serial com o Arduino. |
| psutil | Monitoramento da utilização da CPU. |
| wmi | Consulta dos sensores disponibilizados via WMI. |
| pywin32 | Integração do Python com as APIs do Windows. |
| datetime | Obtenção da data e do horário do sistema. |
| time | Gerenciamento dos intervalos de atualização. |
| os | Verificação de arquivos e inicialização de programas. |

As bibliotecas `datetime`, `time` e `os` fazem parte da biblioteca padrão do Python.

## 10. Instalação do projeto

### 10.1. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 10.2. Ativar o ambiente virtual

No PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No CMD:

```cmd
.venv\Scripts\activate.bat
```

### 10.3. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 10.4. Instalar as bibliotecas do Arduino

No Gerenciador de Bibliotecas da Arduino IDE, instale:

- LiquidCrystal I2C.

A biblioteca Wire já acompanha a Arduino IDE.

## 11. Configuração do LibreHardwareMonitor

Baixe o LibreHardwareMonitor, extraia os arquivos e execute o programa como administrador.

O LibreHardwareMonitor disponibiliza informações sobre os sensores internos do computador através da interface WMI.

O namespace utilizado pelo projeto é:

```python
namespace = r"root\LibreHardwareMonitor"
```

O caminho do executável deve ser configurado de acordo com o local de instalação:

```python
CAMINHO_LHM = (
    r"C:\caminho\LibreHardwareMonitor"
    r"\LibreHardwareMonitor.exe"
)
```

O namespace WMI não corresponde ao caminho físico do executável.

## 12. Configuração da comunicação serial

No arquivo `monitor.py`, configure:

```python
PORTA = "COM9"
BAUD_RATE = 9600
INTERVALO = 5
```

| Configuração | Descrição |
|---|---|
| PORTA | Porta serial utilizada pelo microcontrolador. |
| BAUD_RATE | Velocidade da comunicação serial. |
| INTERVALO | Intervalo de atualização do hardware, em segundos. |

Para identificar as portas disponíveis:

```bash
python -m serial.tools.list_ports -v
```

A porta COM pode variar entre computadores.

## 13. Documentação do código Python

### 13.1. conectar_hardware()

Estabelece uma conexão com a interface WMI do LibreHardwareMonitor.

Responsabilidades:

- Acessar o namespace WMI.
- Verificar a disponibilidade dos sensores.
- Retornar a conexão estabelecida.
- Retornar `None` caso a conexão não esteja disponível.

### 13.2. iniciar_hardware()

Responsável pela inicialização do LibreHardwareMonitor.

Responsabilidades:

- Verificar se o programa já está disponível.
- Verificar a existência do executável.
- Solicitar sua execução com privilégios administrativos.
- Realizar tentativas de conexão com a interface WMI.

### 13.3. listar_sensores(hardware)

Responsável pelo diagnóstico dos sensores disponíveis.

Informações apresentadas:

- Nome do sensor.
- Identificador.
- Tipo.
- Valor atual.

Essa função facilita a identificação de incompatibilidades entre diferentes componentes de hardware.

### 13.4. buscar_sensor(sensores, dispositivos, tipo, nomes)

Responsável por localizar sensores específicos.

| Parâmetro | Descrição |
|---|---|
| sensores | Coleção de sensores disponíveis. |
| dispositivos | Identificadores dos dispositivos procurados. |
| tipo | Categoria do sensor, como Temperature ou Load. |
| nomes | Lista de possíveis nomes do sensor, em ordem de prioridade. |

Retorna o valor numérico do sensor encontrado ou `N/D`, caso nenhuma leitura compatível esteja disponível.

### 13.5. obter_dados(hardware)

Responsável pela coleta das informações de hardware.

Dados retornados:

```python
return cpu_uso, cpu_temp, gpu_uso, gpu_temp
```

| Variável | Descrição |
|---|---|
| cpu_uso | Percentual de utilização da CPU. |
| cpu_temp | Temperatura da CPU em Celsius. |
| gpu_uso | Percentual de utilização da GPU. |
| gpu_temp | Temperatura da GPU em Celsius. |

A utilização da CPU é obtida através da biblioteca psutil. As demais informações são consultadas através do LibreHardwareMonitor.

### 13.6. porcentagem(valor)

Formata os valores de utilização da CPU e GPU.

Exemplo:

```text
25 → 25%
```

### 13.7. temperatura(valor)

Formata os valores de temperatura.

Exemplo:

```text
48 → 48~C
```

O caractere `~` é utilizado como marcador para o símbolo de grau, sendo convertido pelo firmware do Arduino.

### 13.8. enviar_display(arduino, linha1, linha2)

Responsável pela transmissão das informações ao Arduino.

A função limita cada linha a 16 caracteres e completa os espaços restantes.

```python
linha1 = linha1[:16].ljust(16)
linha2 = linha2[:16].ljust(16)

mensagem = f"{linha1}|{linha2}\n"

arduino.write(mensagem.encode("ascii"))
```

### 13.9. main()

Função principal do sistema.

Responsabilidades:

- Inicializar o LibreHardwareMonitor.
- Listar os sensores disponíveis.
- Estabelecer a comunicação serial.
- Coletar as informações de hardware.
- Consultar a data e o horário do Windows.
- Alternar as telas do LCD.
- Enviar os dados ao Arduino.
- Apresentar informações de diagnóstico no terminal.

## 14. Documentação do código Arduino

### 14.1. Bibliotecas utilizadas

```cpp
#include <Wire.h>
#include <LiquidCrystal_I2C.h>
```

### 14.2. Configuração do display

```cpp
LiquidCrystal_I2C lcd(0x27, 16, 2);
```

| Parâmetro | Descrição |
|---|---|
| 0x27 | Endereço I2C do display. |
| 16 | Número de colunas. |
| 2 | Número de linhas. |

Alguns modelos utilizam o endereço `0x3F`.

### 14.3. setup()

Responsável pela inicialização do microcontrolador.

```cpp
void setup() {
    Serial.begin(9600);
    Wire.begin();

    lcd.init();
    lcd.backlight();

    lcd.print("Aguardando PC...");
}
```

Essa função é executada uma única vez durante a inicialização do Arduino.

### 14.4. escreverLinha()

Responsável por escrever uma linha completa no display LCD.

Também realiza a substituição do caractere `~` pelo símbolo de grau Celsius e preenche os espaços restantes da linha.

### 14.5. loop()

Responsável pelo recebimento contínuo das informações enviadas pelo computador.

```cpp
void loop() {
    if (Serial.available() > 0) {

        String dados = Serial.readStringUntil('\n');

        int separador = dados.indexOf('|');

        if (separador != -1) {

            String linha1 = dados.substring(0, separador);
            String linha2 = dados.substring(separador + 1);

            escreverLinha(0, linha1);
            escreverLinha(1, linha2);
        }
    }
}
```

## 15. Protocolo de comunicação

O sistema utiliza um protocolo textual personalizado através da comunicação serial.

Formato:

```text
LINHA_1|LINHA_2\n
```

| Elemento | Responsabilidade |
|---|---|
| LINHA_1 | Conteúdo da primeira linha do LCD. |
| LINHA_2 | Conteúdo da segunda linha do LCD. |
| Separador vertical | Separação entre as duas linhas. |
| \n | Indicação do final da mensagem. |
| ASCII | Codificação dos dados transmitidos. |

Exemplo de mensagem:

```text
CPU Uso: 25%|CPU Temp: 48~C
```

O Arduino recebe a mensagem, separa os conteúdos e apresenta cada informação na respectiva linha.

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

Os valores apresentados são ilustrativos.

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

O horário é consultado continuamente, mas permanece visível apenas durante a tela de relógio.

Os intervalos podem sofrer pequenas variações conforme o tempo de processamento e de comunicação.

## 18. Execução do sistema

1. Conectar o Arduino ao computador.
2. Carregar o firmware através da Arduino IDE.
3. Fechar o Monitor Serial.
4. Verificar a porta COM disponível.
5. Ativar o ambiente virtual Python.
6. Executar o monitoramento.

```bash
python monitor.py
```

Exemplo de saída:

```text
LibreHardwareMonitor conectado!
Arduino conectado!

Hora: 19:19:05 | CPU: 18% | CPU Temp: 48~C
```

## 19. Inicialização automática com Windows

Criar um arquivo chamado `iniciar.bat`:

```bat
@echo off
cd /d "%~dp0"
start "" ".venv\Scripts\pythonw.exe" "monitor.py"
exit
```

Para configurar a inicialização automática, pressione `Win + R` e execute:

```text
shell:startup
```

Adicione um atalho do arquivo `iniciar.bat` à pasta de inicialização.

O sistema será iniciado quando o usuário entrar no Windows.

A inicialização do LibreHardwareMonitor poderá solicitar autorização administrativa. O código atual também exige que o Arduino esteja disponível na porta configurada.

## 20. Tratamento de erros

| Erro | Possível causa | Solução |
|---|---|---|
| 0x8004100e | Namespace WMI indisponível. | Verificar o LibreHardwareMonitor. |
| 0x80041003 | Permissão insuficiente. | Verificar as permissões administrativas. |
| N/D | Sensor indisponível ou incompatível. | Consultar a lista de sensores. |
| Access denied | Porta serial ocupada. | Fechar outros programas que utilizam a porta. |
| Semaphore timeout 121 | Falha na comunicação serial. | Verificar porta COM, cabo e driver. |
| LiquidCrystal_I2C.h not found | Biblioteca não instalada. | Instalar a biblioteca na Arduino IDE. |
| LCD sem informações | Endereço ou conexão incorreta. | Verificar I2C, contraste e alimentação. |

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

O sistema deve utilizar privilégios administrativos somente quando necessários e não deve transmitir informações para serviços externos.

## 22. Limitações atuais

- Dependência do sistema operacional Windows.
- Dependência do LibreHardwareMonitor.
- Necessidade de execução do programa Python no computador.
- Porta serial configurada manualmente.
- Compatibilidade dos sensores dependente do hardware.
- Ausência de reconexão automática da porta USB.
- Ausência de instalador independente.
- Impossibilidade de acessar diretamente os sensores do computador utilizando somente o Arduino.

## 23. Melhorias futuras

- [ ] Detecção automática da porta serial.
- [ ] Reconexão automática do Arduino.
- [ ] Monitoramento da utilização da memória RAM.
- [ ] Monitoramento da memória VRAM.
- [ ] Monitoramento do consumo energético.
- [ ] Monitoramento da velocidade das ventoinhas.
- [ ] Suporte a múltiplas GPUs.
- [ ] Configuração através de arquivo JSON.
- [ ] Registro de informações em arquivos de log.
- [ ] Testes unitários.
- [ ] Testes de integração.
- [ ] Pipeline de integração contínua com GitHub Actions.
- [ ] Geração de executável independente com PyInstaller.
- [ ] Criação de instalador para Windows.
- [ ] Interface gráfica de configuração.
- [ ] Suporte ao ESP32.
- [ ] Comunicação via Wi-Fi.
- [ ] Suporte a displays OLED e TFT.

## 24. Status do projeto

**Em desenvolvimento.**

A comunicação serial e a coleta do horário e da utilização da CPU estão em fase de validação.

A leitura da temperatura da CPU e das informações da GPU ainda depende da identificação e validação dos sensores disponíveis no computador.

## 25. Autor

**Gabriel Henrique de Matos Sena**

Estudante de Engenharia de Software.

Projeto desenvolvido para aplicação prática de conhecimentos em programação, sistemas embarcados, integração de software e hardware, monitoramento de sistemas e comunicação serial.
