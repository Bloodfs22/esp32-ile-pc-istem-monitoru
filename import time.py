import time
import subprocess
import psutil
import serial


PORT = 'COM14'
BAUD = 115200

def get_gpu_info():
    try:
        out = subprocess.check_output(
            ['nvidia-smi', '--query-gpu=utilization.gpu,temperature.gpu', '--format=csv,noheader,nounits'],
            encoding='utf-8',
            creationflags=subprocess.CREATE_NO_WINDOW if hasattr(subprocess, 'CREATE_NO_WINDOW') else 0
        )
        util, temp = out.strip().split(',')
        return int(util.strip()), int(temp.strip())
    except Exception:
        return 0, 0

ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)  # ESP32 acilisi icin bekle
print("Veri gonderiliyor... Durdurmak icin Ctrl+C")

try:
    while True:
        cpu = int(psutil.cpu_percent(interval=1))
        ram = int(psutil.virtual_memory().percent)
        gpu, gpu_temp = get_gpu_info()

        mesaj = f"{cpu},{ram},{gpu},{gpu_temp}\n"
        ser.write(mesaj.encode('utf-8'))
        print("Gonderildi:", mesaj.strip())
except KeyboardInterrupt:
    ser.close()
    print("Durduruldu.")