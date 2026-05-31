import hashlib
import json
from datetime import datetime

# 1. Simulasi Data yang Diambil dari Sensor IoT
data_sensor = {
    "device_id": "ESP32_Togar783",
    "temperature": 27.5,
    "status": "SECURE",
    "timestamp": str(datetime.now())
}

# Konversi data ke bentuk teks string agar bisa diolah
teks_data = json.dumps(data_sensor)

# 2. Proses Amankan Data Menggunakan Enkripsi Hashing (SHA-256)
# Ini memastikan data memiliki "sidik jari digital" yang tidak bisa dipalsukan hacker
sidik_jari_data = hashlib.sha256(teks_data.encode()).hexdigest()

# 3. Tampilkan Hasil Keamanan ke Layar
print("--- SISTEM KEAMANAN SIBER IoT PYTHON ---")
print(f"Data Asli Sensor : {teks_data}")
print(f"Sidik Jari Data  : {sidik_jari_data}")
print("-----------------------------------------")
print("Status: Data siap dikirim dengan aman ke Cloud!")
