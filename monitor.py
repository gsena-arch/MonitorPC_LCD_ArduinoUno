import serial
import psutil
import wmi
import time
import os
import math
import re
from pathlib import Path
from datetime import datetime
from serial.tools import list_ports

# ==============================
# CONFIGURACOES
# ==============================

BAUD_RATE = 9600
INTERVALO = 5

CAMINHO_LHM = (
    Path.home()
    / "Downloads"
    / "LibreHardwareMonitor-net472"
    / "LibreHardwareMonitor.exe"
)

# ==============================
# DETECCAO AUTOMATICA DO ARDUINO
# ==============================

def detectar_arduino():
    identificadores = [
        "arduino", "ch340", "ch341", "ch9102", "cp210",
        "ftdi", "usb serial", "usb-serial", "usb serial device"
    ]

    # VIDs/PIDs comuns de placas e conversores USB-serial.
    usb_serial_ids = {
        (0x1A86, 0x7523), (0x1A86, 0x5523), (0x1A86, 0x55D4),
        (0x10C4, 0xEA60), (0x0403, 0x6001),
    }
    portas = sorted(list_ports.comports())
    candidatos = []
    print("Procurando Arduino...")

    for porta in portas:
        print(f"Porta: {porta.device} - {porta.description}")
        descricao = f"{porta.description} {porta.manufacturer} {porta.hwid}".lower()

        if (
            porta.vid in (0x2341, 0x2A03)
            or (porta.vid, porta.pid) in usb_serial_ids
            or any(item in descricao for item in identificadores)
        ):
            candidatos.append(porta)

    if len(candidatos) == 1:
        porta = candidatos[0].device
        print(f"Arduino provavel identificado: {porta}")
        return porta

    if not portas:
        raise RuntimeError("Nenhuma porta serial encontrada. Verifique o cabo USB e os drivers.")

    if not candidatos:
        print("Arduino nao identificado automaticamente. Selecione a porta correta:")
        candidatos = portas
    else:
        print("Multiplos dispositivos compativeis encontrados:")

    for indice, porta in enumerate(candidatos, start=1):
        print(f"{indice} - {porta.device}: {porta.description}")

    while True:
        escolha = input("Selecione o Arduino (0 para cancelar): ").strip()
        if escolha == "0":
            raise RuntimeError("Selecao cancelada.")
        try:
            indice = int(escolha)
        except ValueError:
            print("Digite um numero valido.")
            continue
        if 1 <= indice <= len(candidatos):
            return candidatos[indice - 1].device
        print("Porta invalida!")

# ==============================
# CONEXAO COM HARDWARE
# ==============================

def conectar_hardware():
    try:
        hardware = wmi.WMI(namespace=r"root\LibreHardwareMonitor")
        if hardware.Sensor():
            return hardware
    except Exception as erro:
        print(f"Erro na conexao WMI: {erro}")
    return None


def iniciar_hardware():
    hardware = conectar_hardware()

    if hardware is not None:
        print("LibreHardwareMonitor conectado!")
        return hardware

    if not os.path.isfile(CAMINHO_LHM):
        print("LibreHardwareMonitor nao encontrado!")
        print(f"Caminho procurado: {CAMINHO_LHM}")
        return None

    try:
        os.startfile(str(CAMINHO_LHM), "runas")
        print("Iniciando LibreHardwareMonitor...")
    except OSError as erro:
        print(f"Erro: {erro}")
        return None

    for tentativa in range(20):
        time.sleep(1)
        hardware = conectar_hardware()
        if hardware is not None:
            print("LibreHardwareMonitor conectado!")
            return hardware

    print("Interface WMI indisponivel.")
    return None

# ==============================
# DIAGNOSTICO DOS SENSORES
# ==============================

def listar_sensores(hardware):
    if hardware is None:
        print("Nenhum hardware conectado.")
        return

    sensores = hardware.Sensor()
    print("\nSensores encontrados:", len(sensores))
    print("=" * 60)

    for sensor in sensores:
        if sensor.SensorType in ["Temperature", "Load"]:
            print(f"Nome: {sensor.Name}")
            print(f"ID: {sensor.Identifier}")
            print(f"Tipo: {sensor.SensorType}")
            print(f"Valor: {sensor.Value}")
            print("-" * 60)

# ==============================
# BUSCAR SENSOR
# ==============================

# Guarda a origem da ultima leitura para evitar mensagens repetidas.
_sensores_selecionados = {}


def valor_valido(valor, tipo):
    try:
        valor = float(valor)
    except (TypeError, ValueError, OverflowError):
        return None

    if not math.isfinite(valor):
        return None

    # Computador convencional: descarta temperatura zero ou implausivel.
    if tipo == "Temperature" and not 0 < valor <= 130:
        return None

    # Zero por cento de utilizacao e uma leitura valida.
    if tipo == "Load" and not 0 <= valor <= 100:
        return None

    return valor


def buscar_sensor(sensores, dispositivos, tipo, nomes, padroes=(), rotulo=None):
    candidatos = []
    for sensor in sensores:
        identificador = str(sensor.Identifier).lower()
        if sensor.SensorType != tipo:
            continue
        if not any(dispositivo in identificador for dispositivo in dispositivos):
            continue

        valor = valor_valido(sensor.Value, tipo)
        if valor is not None:
            candidatos.append((sensor, valor))

    escolhido = None
    for nome in nomes:
        for sensor, valor in candidatos:
            if str(sensor.Name).strip().casefold() == nome.casefold():
                escolhido = (sensor, valor)
                break
        if escolhido is not None:
            break

    # Alternativas restritas a nomes conhecidos de nucleos/CCDs.
    if escolhido is None:
        for padrao in padroes:
            encontrados = [
                (sensor, valor) for sensor, valor in candidatos
                if re.fullmatch(padrao, str(sensor.Name).strip(), re.IGNORECASE)
            ]
            if encontrados:
                escolhido = max(encontrados, key=lambda item: item[1])
                break

    if escolhido is None:
        if rotulo and (rotulo not in _sensores_selecionados or _sensores_selecionados[rotulo] is not None):
            print(f"{rotulo}: nenhum sensor valido encontrado.")
            _sensores_selecionados[rotulo] = None
        return "N/D"

    sensor, valor = escolhido
    if rotulo and _sensores_selecionados.get(rotulo) != sensor.Identifier:
        print(f"{rotulo}: {sensor.Name} [{sensor.Identifier}] = {valor}")
        _sensores_selecionados[rotulo] = sensor.Identifier
    return round(valor)

# ==============================
# COLETAR DADOS
# ==============================

def obter_dados(hardware):
    cpu_uso = round(psutil.cpu_percent())
    cpu_temp = "N/D"
    gpu_uso = "N/D"
    gpu_temp = "N/D"

    if hardware is None:
        return cpu_uso, cpu_temp, gpu_uso, gpu_temp

    try:
        sensores = hardware.Sensor()
        cpu_temp = buscar_sensor(
            sensores, ["amdcpu", "intelcpu"], "Temperature",
            ["Core (Tctl/Tdie)", "CPU (Tctl/Tdie)", "CPU Package",
             "Core (Tdie)", "CPU (Tdie)", "Core (Tctl)", "CPU (Tctl)",
             "CCDs Average (Tdie)", "Core Average", "Core Max", "CPU Core"],
            padroes=(r"(?:CPU )?CCD\s*\d+\s*\(Tdie\)",
                     r"(?:CPU )?Core\s*#?\s*\d+(?:\s*\(Tdie\))?"),
            rotulo="CPU Temp"
        )
        gpu_temp = buscar_sensor(
            sensores, ["gpu-amd", "gpu-nvidia", "gpu-intel"], "Temperature",
            ["GPU Core", "GPU Temperature", "GPU Hot Spot", "GPU Hotspot", "GPU Junction"],
            rotulo="GPU Temp"
        )
        gpu_uso = buscar_sensor(
            sensores, ["gpu-amd", "gpu-nvidia", "gpu-intel"], "Load",
            ["GPU Core", "GPU Total", "GPU D3D 3D", "GPU 3D", "D3D 3D"],
            rotulo="GPU Uso"
        )
    except Exception as erro:
        print(f"Erro nos sensores: {erro}")

    return cpu_uso, cpu_temp, gpu_uso, gpu_temp

# ==============================
# FORMATACAO
# ==============================

def porcentagem(valor):
    return "N/D" if valor == "N/D" else f"{valor}%"


def temperatura(valor):
    return "N/D" if valor == "N/D" else f"{valor}~C"

# ==============================
# COMUNICACAO COM LCD
# ==============================

def enviar_display(arduino, linha1, linha2):
    linha1 = linha1[:16].ljust(16)
    linha2 = linha2[:16].ljust(16)
    mensagem = f"{linha1}|{linha2}\n"
    arduino.write(mensagem.encode("ascii"))

# ==============================
# PROGRAMA PRINCIPAL
# ==============================

def main():
    porta = detectar_arduino()
    hardware = iniciar_hardware()
    listar_sensores(hardware)

    with serial.Serial(porta, BAUD_RATE, write_timeout=2) as arduino:
        time.sleep(2)
        print(f"\nArduino conectado na porta {porta}!")

        psutil.cpu_percent()
        time.sleep(1)
        dados = obter_dados(hardware)
        inicio = time.monotonic()
        ultima_atualizacao = inicio

        while True:
            agora = time.monotonic()

            if agora - ultima_atualizacao >= INTERVALO:
                if hardware is None:
                    hardware = conectar_hardware()
                dados = obter_dados(hardware)
                ultima_atualizacao = agora

            cpu_uso, cpu_temp, gpu_uso, gpu_temp = dados
            data_atual = datetime.now()
            horario = data_atual.strftime("%H:%M:%S")
            data = data_atual.strftime("%d/%m/%Y")
            tela = int((agora - inicio) // INTERVALO) % 3

            if tela == 0:
                linha1 = f"Hora: {horario}"
                linha2 = f"Data: {data}"
            elif tela == 1:
                linha1 = f"CPU Uso: {porcentagem(cpu_uso)}"
                linha2 = f"CPU Temp: {temperatura(cpu_temp)}"
            else:
                linha1 = f"GPU Uso: {porcentagem(gpu_uso)}"
                linha2 = f"GPU Temp: {temperatura(gpu_temp)}"

            enviar_display(arduino, linha1, linha2)

            print(
                f"Hora: {horario} | "
                f"CPU: {porcentagem(cpu_uso)} | "
                f"CPU Temp: {temperatura(cpu_temp).replace('~', '°')} | "
                f"GPU: {porcentagem(gpu_uso)} | "
                f"GPU Temp: {temperatura(gpu_temp).replace('~', '°')}"
            )
            time.sleep(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nMonitoramento encerrado.")
    except Exception as erro:
        print(f"Erro: {erro}")
        raise SystemExit(1)
