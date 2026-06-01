import socket
import ssl
import json
import threading
import logging

# Setup Logging standar industri untuk audit forensik siber
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[logging.StreamHandler()]
)

def handle_client(secure_client_sock, addr):
    """Menangani setiap perangkat IoT di thread terpisah (Scalable)"""
    logging.info(f"Mulai TLS Handshake & Sesi Aman dengan {addr}")
    try:
        while True:
            # Membaca data yang masuk
            data = secure_client_sock.recv(2048).decode('utf-8')
            if not data:
                break
                
            # LEVEL EXPERT: Data didekripsi secara real-time di memori aman
            parsed_data = json.loads(data)
            logging.info(f"Data Berhasil Didekripsi dari {addr}: {parsed_data['device_id']}")
            
            # Simulasi Validasi Token Keamanan
            if "secret_token" in parsed_data:
                logging.info(f"Akses Diterima untuk Perangkat: {parsed_data['device_id']}")
                
            # Kirim balasan balik ke IoT device (Acknowledge)
            response = {"status": "SUCCESS", "code": 200}
            secure_client_sock.sendall(json.dumps(response).encode('utf-8'))
            
    except json.JSONDecodeError:
        logging.error(f"Siber Anomali: Format data dari {addr} bukan JSON valid!")
    except ssl.SSLError as e:
        logging.error(f"Siber Serangan/Error TLS dari {addr}: {e}")
    except Exception as e:
        logging.error(f"Error handling {addr}: {e}")
    finally:
        secure_client_sock.close()
        logging.info(f"Koneksi aman dengan {addr} ditutup.")

def jalankan_server_expert():
    host = "127.0.0.1"
    port = 8883
    
    # 1. Inisialisasi Konteks SSL/TLS Tingkat Tinggi
    # Menggunakan PROTOCOL_TLS_SERVER yang otomatis memilih TLS v1.2 atau v1.3 (paling aman)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    
    # 2. Muat Sertifikat dan Kunci Privat yang kita buat tadi
    try:
        context.load_cert_chain(certfile="server.crt", keyfile="server.key")
    except FileNotFoundError:
        logging.critical("Sertifikat 'server.crt' atau 'server.key' tidak ditemukan! Jalankan OpenSSL dulu.")
        return

    # 3. Setup Socket Server Utama
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen(100) # Mampu menampung antrean hingga 100 perangkat IoT sekaligus
    
    logging.info(f"🎯 CYBER-IOT EXPERT SERVER aktif di port {port} (Terlindungi TLS/SSL)")

    try:
        while True:
            # Menerima koneksi TCP mentah
            client_sock, addr = server.accept()
            
            try:
                # 4. Bungkus socket TCP dengan enkripsi TLS resmi (Sisi Server)
                secure_client_sock = context.wrap_socket(client_sock, server_side=True)
                
                # 5. Multithreading: Lempar ke pekerja latar belakang agar server tidak antre
                client_thread = threading.Thread(
                    target=handle_client, 
                    args=(secure_client_sock, addr),
                    daemon=True # Otomatis mati jika server utama dimatikan
                )
                client_thread.start()
                
            except ssl.SSLError as e:
                logging.error(f"Gagal melakukan TLS Handshake dengan {addr}: {e}")
                client_sock.close()
                
    except KeyboardInterrupt:
        logging.info("\n[-] Server dihentikan secara aman oleh Administrator.")
    finally:
        server.close()

if __name__ == "__main__":
    jalankan_server_expert()
