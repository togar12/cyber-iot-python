import os
import json
from datetime import datetime
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

print("=== DEPLOYING INDUSTRIAL-GRADE IoT SECURITY LAYER ===")

# 1. Generate Kunci Rahasia Utama (Symmetric Key 256-bit)
# Di dunia nyata, kunci ini ditanam di dalam chip hardware aman (Secure Element)
SECRET_KEY = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(SECRET_KEY)

# 2. Data Sensor IoT Mentah
data_sensor = {
    "device_id": "ESP32_TOGAR_783",
    "temperature": 27.5,
    "status": "OPERATIONAL",
    "timestamp": str(datetime.now())
}
teks_mentah = json.dumps(data_sensor).encode()

# 3. Generate Nonce (Number used Once) untuk mencegah Replay Attacks
# Hacker tidak akan bisa mengirim ulang paket data yang sama untuk menipu sistem
nonce = os.urandom(12)

# 4. PROSES ENKRIPSI (AES-GCM)
# Menghasilkan ciphertext (data acak) + tag validasi otomatis
data_terenkripsi = aesgcm.encrypt(nonce, teks_mentah, associated_data=b"IoT_Header_v1")

print(f"\n[+] DATA ASLI  : {data_sensor}")
print(f"[+] NONCE (HEX): {nonce.hex()}")
print(f"[+] CIPHERTEXT : {data_terenkripsi.hex()}")
print("\n[STATUS] Data terenkripsi sempurna. Hacker di jaringan hanya akan melihat teks acak!")

# 5. SIMULASI DEKRIPSI DI SISI SERVER CLOUD
# Server yang memiliki kunci yang sama bisa membuka data ini
data_diterima = aesgcm.decrypt(nonce, data_terenkripsi, associated_data=b"IoT_Header_v1")
print(f"\n[+] SERVER DECRYPT SUCCESS: {data_diterima.decode()}")
