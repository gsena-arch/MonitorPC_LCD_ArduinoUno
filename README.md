# MonitorPC — Monitoramento de Hardware com Arduino

## 1. Sobre o projeto

O MonitorPC é um sistema de monitoramento de hardware desenvolvido utilizando Python, C++ e Arduino, com o objetivo de apresentar informações do computador em tempo real através de um display LCD 16x2 com comunicação I2C.

O sistema realiza a coleta de informações do Windows e dos sensores internos do computador, transmitindo os dados ao Arduino por meio da comunicação serial USB. A aplicação pode ser empacotada como executável, funcionar em segundo plano e iniciar automaticamente no login do Windows. O firmware apaga o LCD quando a comunicação é interrompida.

## 2. Funcionalidades

- Exibição do horário e da data do Windows.
- Monitoramento do uso da CPU e da GPU e de suas temperaturas, quando disponíveis.
- Alternância automática entre três telas do LCD.
- Comunicação serial USB a 9600 baud.
- Detecção automática de um candidato serial único e seleção interativa pelo terminal em caso de dúvida.
- Avanço manual das telas por botão e leitura separada do hotspot da GPU.
- Consulta de sensores via WMI e diagnóstico pelo terminal.
- Executável sem console e instalação opcional no login do usuário.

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

O PC envia as linhas do LCD e o Arduino devolve o comando de avanço pelo mesmo cabo USB.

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
├── versao.py
├── LICENSE
├── requirements-build.txt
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
| `monitor.py` | Coleta, comunicação serial, reconexão e diagnóstico. |
| `versao.py` | Versão SemVer e geração dos metadados do executável Windows. |
| `LICENSE` | Licença MIT do projeto. |
| `requirements-build.txt` | Dependências de execução e de compilação com PyInstaller. |
| `monitor.ino` | Firmware do LCD e controle de inatividade. |
| `requirements.txt` | Dependências de execução. |
| `gerar_exe.bat` | Criação do ambiente virtual, instalação das dependências e compilação. |
| `instalar_inicializacao.bat` | Cópia do executável, criação do atalho de login e início do monitoramento. |
| `desativar_inicializacao.bat` | Remoção do atalho e encerramento do executável instalado. |
| `.gitignore` | Exclusão dos arquivos gerados e locais do versionamento. |
| `README.md` | Documentação técnica do projeto. |

A instalação copia apenas `MonitorPC.exe` para `%LOCALAPPDATA%\MonitorPC` e cria um atalho na pasta de inicialização do usuário.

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

### Botão opcional no Arduino Uno

Conecte um botão normalmente aberto entre **D2 e GND**. O firmware usa `INPUT_PULLUP`. Sem o botão, as telas continuam alternando automaticamente.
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

As versões de execução estão fixadas em [requirements.txt](requirements.txt). Para compilar no Windows, use [requirements-build.txt](requirements-build.txt), que inclui as dependências de execução, o PyInstaller e suas dependências. O conjunto foi testado com Python 3.11.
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

O código utiliza também `datetime`, `time`, `os`, `pathlib`, `math`, `re`, `logging` e `sys`, integrantes da biblioteca padrão do Python no Windows. Não é necessário instalá-las separadamente.

## 10. Instalação do projeto

### 10.1. Instalação automática

Execute `gerar_exe.bat` na pasta do projeto. O script reutiliza o interpretador de `.venv` ou cria o ambiente com `py -3` ou `python`, instala as dependências e o PyInstaller e testa as importações antes de compilar o executável.

### 10.2. Instalação manual (CMD)

```cmd
python -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install -r requirements-build.txt
python -m PyInstaller --version
```

Caso a ativação seja bloqueada no PowerShell, utilize diretamente o interpretador do ambiente virtual, sem modificar a política de execução:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-build.txt
```

### 10.3. Compilação do executável

```cmd
.venv\Scripts\python.exe versao.py
.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onefile --noconsole --name MonitorPC --version-file build\versao.txt --hidden-import win32timezone monitor.py
```

O resultado será `dist\MonitorPC.exe`. A compilação deve ser realizada no Windows.

### 10.4. Bibliotecas do Arduino

Instale LiquidCrystal I2C pelo Gerenciador de Bibliotecas da Arduino IDE. A biblioteca Wire acompanha o ambiente Arduino.

## 11. Configuração do LibreHardwareMonitor

O programa consulta primeiro `root\LibreHardwareMonitor` via WMI. Se já houver sensores, não precisa localizar o executável. Caso contrário, procura apenas:

```text
%USERPROFILE%\Downloads\LibreHardwareMonitor-net472\LibreHardwareMonitor.exe
```

Esse caminho é montado a partir de `Path.home()`, sem consultar o redirecionamento de Downloads. Mantenha as DLLs junto do executável. Para usar outra pasta, abra o LibreHardwareMonitor antes do MonitorPC ou altere `CAMINHO_LHM` e recompile.

**O início automático do LibreHardwareMonitor usa `runas` e pode abrir o prompt do UAC**, inclusive no login. Após solicitar a abertura, o MonitorPC faz até 20 consultas com pausas de um segundo. Se não conseguir conectar, ainda pode mostrar data, hora e uso da CPU.

## 12. Comunicação serial

A conexão usa 9600 baud. Feche o Monitor Serial da Arduino IDE antes de iniciar. Para listar as portas no CMD:

```cmd
.venv\Scripts\python.exe -m serial.tools.list_ports -v
```

## 13. Código Python

### 13.1. Diagnóstico

O MonitorPC registra conexões, avisos de seleção de porta e falhas seriais ou de configuração em `%LOCALAPPDATA%\MonitorPC\monitor.log`, inclusive na execução sem console. O log usa UTF-8, com rotação em 1.000.000 bytes e até duas cópias anteriores. As leituras periódicas e a lista de sensores aparecem apenas no terminal.

### 13.2. Seleção da porta

Na primeira busca automática, `detectar_arduino()` compara VID/PID, descrição, fabricante e identificador de hardware. Seleciona um candidato único sem confirmar o firmware. Sem portas disponíveis, o programa permanece aberto e aguarda a conexão do Arduino.

Para fixar a porta, crie `%LOCALAPPDATA%\MonitorPC\porta.txt` em UTF-8 com apenas o nome da porta, por exemplo `COM9`. O arquivo tem prioridade sobre a detecção automática. Se a porta estiver indisponível, o programa aguarda sem escolher outra. Remova o arquivo para voltar à seleção automática. A configuração é relida a cada tentativa de conexão, não durante uma conexão ativa.

Se a primeira busca não identificar um candidato único e houver portas disponíveis, o terminal permite escolher uma delas ou digitar 0 para cancelar. Sem console, o programa registra um aviso e continua tentando.

### 13.3. Conexão WMI

`conectar_hardware()` exige uma consulta com sensores. `iniciar_hardware()` tenta abrir o LibreHardwareMonitor somente na inicialização, conforme a seção 11.

### 13.4. Recuperação de falhas

Sem uma porta selecionada ou após uma falha de comunicação serial, o MonitorPC aguarda **2 segundos** antes de tentar novamente. Na reconexão automática, procura a placa anterior pelo VID/PID e, quando disponível, pelo número de série. Após abrir a porta, espera mais dois segundos pela reinicialização do Uno.

Enquanto a conexão WMI for `None`, o programa tenta conectar novamente a cada coleta. Um erro de leitura em `obter_dados()` não descarta a conexão existente.

### 13.5. `listar_sensores(hardware)`

Imprime no terminal nome, identificador, tipo e valor dos sensores de temperatura e utilização, facilitando o diagnóstico de incompatibilidades.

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
return cpu_uso, cpu_temp, gpu_uso, gpu_temp, gpu_hotspot
```

| Variável | Origem |
|---|---|
| `cpu_uso` | `psutil.cpu_percent()` |
| `cpu_temp` | Sensores AMD/Intel via WMI, com prioridade para Tctl/Tdie ou CPU Package e alternativas de núcleo/CCD. |
| `gpu_uso` | Sensores de carga da GPU via WMI. |
| `gpu_temp` | GPU Core, GPU Temperature ou GPU Edge. |
| `gpu_hotspot` | GPU Hot Spot, GPU Hotspot, GPU Junction ou GPU Junction Temperature. |

Sensores de núcleo, CCD e hotspot podem medir regiões diferentes; as alternativas não são necessariamente equivalentes ao sensor principal. A origem selecionada é impressa no terminal. Se não houver leitura válida, o resultado é `N/D`.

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

### 13.11. `main()`

Configura o log, inicia a coleta WMI, lista os sensores, seleciona a porta e abre a serial. Aguarda dois segundos pela placa e prepara a primeira leitura da CPU. O comando `N` avança uma tela e reinicia a contagem de cinco segundos para a próxima troca automática, sem reiniciar o intervalo de coleta.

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

### 14.2. Botão e firmware

O [firmware completo](arduino/monitor/monitor.ino) é a referência para gravação. A cada passagem pelo laço, `verificarBotao()` verifica o pino 2. Após 30 ms de estado estável, a transição para nível baixo envia um byte ASCII `N` ao PC. Manter o botão pressionado não repete o comando.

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
| Separador ASCII 124 | 1 byte |
| Segunda linha, preenchida com espaços | 16 bytes |
| Terminador `\n` | 1 byte |
| Total transmitido | 34 bytes |

Exemplo (os espaços antes do separador e do terminador fazem parte da mensagem):

```text
CPU Uso: 25%    |CPU Temp: 48~C  \n
```

O quadro sem o terminador tem 33 caracteres. O Arduino interpreta `~` como grau e atualiza o temporizador de inatividade ao aceitar o quadro. No sentido inverso, o Arduino envia `N` sem terminador para avançar a tela. Não há confirmação de recebimento nem identificação exclusiva do firmware.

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
|Temp: 58°C/72°C |
+----------------+
```

Na terceira tela, a temperatura principal vem antes da barra e o hotspot depois. A linha é limitada a 16 caracteres; se ambas as temperaturas tiverem três dígitos, o último caractere será cortado.

Os valores apresentados são ilustrativos. Quando não há sensor válido, o LCD exibe `N/D`. Após 10 segundos sem mensagens aceitas, o conteúdo e a iluminação são desligados; a próxima mensagem aceita reativa o LCD.

## 17. Intervalos de atualização

| Informação | Intervalo aproximado |
|---|---|
| Horário | 1 segundo |
| Data | 1 segundo |
| Utilização da CPU | 5 segundos |
| Temperatura da CPU | 5 segundos |
| Utilização da GPU | 5 segundos |
| Temperatura da GPU e hotspot | 5 segundos |
| Alternância das telas | 5 segundos |
| Ciclo completo | 15 segundos |
| Espera entre tentativas de conexão serial | 2 segundos |
| Envio de quadro serial | Aproximadamente 1 segundo |
| Desligamento do LCD sem mensagens | 10 segundos |


O horário é consultado continuamente, mas permanece visível apenas durante a tela de relógio.

Os intervalos podem sofrer pequenas variações conforme o tempo de processamento e de comunicação.

## 18. Execução do sistema

1. Conecte o LCD ao Arduino e carregue o firmware na Arduino IDE.
2. Feche o Monitor Serial para liberar a porta COM.
3. Extraia o LibreHardwareMonitor compatível conforme a seção 11.
4. Para uso avulso, execute `gerar_exe.bat` e abra `dist\MonitorPC.exe`. Para iniciar no login, execute diretamente `instalar_inicializacao.bat`.

Para executar pelo código-fonte durante o desenvolvimento:

```cmd
.venv\Scripts\python.exe monitor.py
```

Use Ctrl+C para encerrar no terminal. Não execute duas cópias ao mesmo tempo: elas podem disputar a mesma porta.

## 19. Inicialização automática com Windows

### 19.1. Instalação ou atualização por usuário

Execute [instalar_inicializacao.bat](instalar_inicializacao.bat) sem privilégios administrativos. Feche antes qualquer cópia aberta pelo Python ou pela pasta `dist`.

1. Se `dist\MonitorPC.exe` não existir ou for mais antigo que `monitor.py`, `versao.py`, `requirements.txt`, `requirements-build.txt` ou `gerar_exe.bat`, o instalador chama `gerar_exe.bat /quiet`. Caso contrário, reutiliza o binário.
2. Se `MonitorPC.lnk` já apontar para outro destino, a instalação para sem sobrescrevê-lo.
3. O script copia o binário para um arquivo temporário, encerra apenas processos do caminho instalado e substitui `%LOCALAPPDATA%\MonitorPC\MonitorPC.exe`.
4. Cria ou atualiza o atalho, verifica o destino e inicia a cópia instalada imediatamente.

Se o processo encerrar nos primeiros cinco segundos, o script informa erro, mas o atalho permanece. Passar nesse teste não confirma comunicação com o LCD. Nos três scripts, `/quiet` suprime a pausa final, não as mensagens nem o UAC.

### 19.2. Verificação da inicialização

Pressione `Win + R` e execute:

```text
shell:startup
```

O atalho deve apontar para o executável instalado. A inicialização acontece **após o login do usuário**, não antes da tela de login. O executável não abre janela de console; o LibreHardwareMonitor pode exibir sua própria janela.

### 19.3. Desativação

Execute `desativar_inicializacao.bat` normalmente. O script só remove o atalho se apontar para o destino esperado e encerra os processos da cópia instalada. Preserva o executável. Se o atalho apontar para outro destino, o script para antes de encerrar processos. Instalações anteriores que usaram tarefas agendadas administrativas devem ser removidas separadamente e podem exigir autorização uma única vez.

## 20. Tratamento de erros

| Erro ou sintoma | Possível causa | Solução |
|---|---|---|
| `No module named PyInstaller` | Dependência ausente no `.venv`. | Execute `gerar_exe.bat` atualizado ou instale as dependências de `requirements-build.txt` no ambiente virtual. |
| Script `.ps1` não assinado | Política de execução do PowerShell. | Utilize os `.bat` corrigidos que não carregam `.ps1`. |
| `0x8004100e` | Namespace WMI indisponível. | Verifique se o LHM está em execução e se a distribuição suporta WMI. |
| `0x80041003` | Permissão insuficiente. | Verifique as permissões necessárias ao LHM e aos sensores. |
| LHM não encontrado | Pasta ou configuração incorreta. | Confira o caminho da seção 11. |
| CPU Temp: `N/D` | Sensor inválido, ausente ou driver indisponível. | Compare os sensores no LHM e execute pelo terminal. |
| GPU: `0%` | GPU ociosa ou sensor de carga selecionado. | Compare durante uma carga gráfica; zero pode ser normal. |
| Arduino ausente ou ambíguo | Porta não encontrada ou vários candidatos. | Confira USB e drivers, consulte `monitor.log` e configure `porta.txt` se necessário (seção 13.2). |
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

A instalação é por usuário. O MonitorPC solicita elevação para abrir o LibreHardwareMonitor quando necessário (seção 11). A coleta e a comunicação serial são locais.

## 22. Limitações e melhorias futuras

- A detecção por conversores genéricos não identifica o firmware de forma exclusiva.
- Não há bloqueio de instâncias duplicadas. Duas cópias podem disputar a mesma porta serial.
- A leitura de temperaturas depende dos sensores e permissões disponíveis. Não há seleção explícita entre várias GPUs.
- Melhorias possíveis incluem validar a posição do separador e o terminador, automatizar testes e adaptar a linha de temperaturas para dois valores de três dígitos.

## 23. Verificação prática

Teste a troca automática e o botão, confira os sensores no terminal e interrompa o envio mantendo o Arduino alimentado. O LCD deve apagar após dez segundos e voltar ao receber um quadro aceito. Para testar a inicialização automática, encerre a sessão, entre novamente e confira o LCD.

## 24. Status do projeto

**Em desenvolvimento.** Nos testes relatados, funcionaram a comunicação serial, o relógio, o uso da CPU e as informações da GPU. A temperatura da CPU ficou pendente de diagnóstico no computador utilizado.

## 25. Autor

**Gabriel Henrique de Matos Sena**

Estudante de Engenharia de Software.

Projeto desenvolvido para aplicação prática de conhecimentos em programação, sistemas embarcados, integração de software e hardware, monitoramento de sistemas e comunicação serial.

## 26. Licença

Este projeto é distribuído sob a [licença MIT](./LICENSE). Você pode usar, modificar e distribuir o código, inclusive para fins comerciais, desde que mantenha os avisos de direitos autorais e de permissão nas cópias ou partes substanciais do software.

## Versionamento semântico

A versão do projeto (aplicativo e firmware) está em `__version__` de `versao.py`. Consulte com `python monitor.py --version`, sem conectar a placa. No Windows, veja **Propriedades → Detalhes → Versão do produto** de `MonitorPC.exe`.

Siga [SemVer 2.0.0](https://semver.org/lang/pt-BR/): em **MAJOR.MINOR.PATCH**, incremente PATCH para correções compatíveis, MINOR para funcionalidades compatíveis e MAJOR para quebras de compatibilidade, zerando os componentes à direita. Durante a fase 0.x, documente mudanças incompatíveis do protocolo serial e incremente MINOR.

Use, por exemplo, `0.2.0-dev.0` em desenvolvimento e `0.2.0-rc.1` para uma candidata. Para publicar, remova o sufixo, recompile, teste e crie a tag correspondente no commit da versão (ex.: `v0.2.0`). Não reutilize tags. O campo numérico do Windows usa MAJOR.MINOR.PATCH.0; os campos de texto preservam a versão completa, inclusive metadados como `+build.42`.
