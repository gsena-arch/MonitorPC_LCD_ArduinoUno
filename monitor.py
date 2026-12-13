
import serial
import psutil
import wmi
import time
import os

from datetime import datetime

# ==============================
# CONFIGURACOES
# ==============================

PORTA = "COM9"
BAUD_RATE = 9600
INTERVALO = 5

CAMINHO_LHM = (
    r"C:\Users\gabri\Downloads"
    r"\LibreHardwareMonitor\LibreHardwareMonitor.exe"
)


# ==============================
# CONEXAO COM HARDWARE
# ==============================

def conectar_hardware():

    try:
        hardware = wmi.WMI(
            namespace=r"root\LibreHardwareMonitor"
        )

        if hardware.Sensor():
            return hardware

    except Exception:
        pass

    return None


def iniciar_hardware():

    hardware = conectar_hardware()

    if hardware is not None:
        print("LibreHardwareMonitor conectado!")
        return hardware

    if not os.path.isfile(CAMINHO_LHM):
        print("LibreHardwareMonitor nao encontrado!")
        return None

    try:
        os.startfile(CAMINHO_LHM, "runas")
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

def buscar_sensor(sensores, dispositivos, tipo, nomes):

    for nome in nomes:

        for sensor in sensores:

            identificador = str(sensor.Identifier).lower()
            nome_sensor = str(sensor.Name).lower()

            dispositivo_valido = any(
                dispositivo in identificador
                for dispositivo in dispositivos
            )

            if (
                dispositivo_valido
                and sensor.SensorType == tipo
                and nome.lower() == nome_sensor
                and sensor.Value is not None
            ):
                return round(float(sensor.Value))

    return "N/D"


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

        # Temperatura da CPU AMD ou Intel
        cpu_temp = buscar_sensor(
            sensores,
            ["amdcpu", "intelcpu"],
            "Temperature",
            [
                "Core (Tctl/Tdie)",
                "CPU (Tctl/Tdie)",
                "Core (Tdie)",
                "CPU Package",
                "Core (Tctl)",
                "CPU Core",
                "Core Average",
                "Core Max"
            ]
        )

        # Temperatura da GPU
        gpu_temp = buscar_sensor(
            sensores,
            ["gpu-amd", "gpu-nvidia", "gpu-intel"],
            "Temperature",
            [
                "GPU Core",
                "GPU Temperature",
                "GPU Hot Spot",
                "GPU Hotspot"
            ]
        )

        # Utilizacao da GPU
        gpu_uso = buscar_sensor(
            sensores,
            ["gpu-amd", "gpu-nvidia", "gpu-intel"],
            "Load",
            [
                "GPU Core",
                "GPU Total",
                "GPU D3D 3D",
                "GPU 3D"
            ]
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

    hardware = iniciar_hardware()

    # Lista os sensores depois da conexao
    listar_sensores(hardware)

    with serial.Serial(
        PORTA,
        BAUD_RATE,
        write_timeout=2
    ) as arduino:

        time.sleep(2)

        print("\nArduino conectado!")

        psutil.cpu_percent()
        time.sleep(1)

        dados = obter_dados(hardware)

        inicio = time.monotonic()
        ultima_atualizacao = inicio

        while True:

            agora = time.monotonic()

            # Atualiza os sensores a cada 5 segundos
            if agora - ultima_atualizacao >= INTERVALO:

                if hardware is None:
                    hardware = conectar_hardware()

                dados = obter_dados(hardware)

                ultima_atualizacao = agora

            cpu_uso, cpu_temp, gpu_uso, gpu_temp = dados

            data_atual = datetime.now()

            horario = data_atual.strftime("%H:%M:%S")
            data = data_atual.strftime("%d/%m/%Y")

            # Alterna as telas
            tela = int(
                (agora - inicio) // INTERVALO
            ) % 3

            if tela == 0:

                linha1 = f"Hora: {horario}"
                linha2 = f"Data: {data}"

            elif tela == 1:

                linha1 = f"CPU Uso: {porcentagem(cpu_uso)}"
                linha2 = f"CPU Temp: {temperatura(cpu_temp)}"

            else:

                linha1 = f"GPU Uso: {porcentagem(gpu_uso)}"
                linha2 = f"GPU Temp: {temperatura(gpu_temp)}"

            enviar_display(
                arduino,
                linha1,
                linha2
            )

            print(
                f"Hora: {horario} | "
                f"CPU: {porcentagem(cpu_uso)} | "
                f"CPU Temp: {temperatura(cpu_temp)} | "
                f"GPU: {porcentagem(gpu_uso)} | "
                f"GPU Temp: {temperatura(gpu_temp)}"
            )

            time.sleep(1)


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\nMonitoramento encerrado.")

    except Exception as erro:
        print(f"Erro: {erro}")
