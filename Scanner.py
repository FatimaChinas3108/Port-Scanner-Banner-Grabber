import socket

def escanear_puertos(ip_objetivo, puerto_inicio, puerto_fin, timeout=2):
    print(f"Escaneando {ip_objetivo} de puerto {puerto_inicio} a {puerto_fin}...")
    print("-" * 50)

    for puerto in range(puerto_inicio, puerto_fin + 1):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(timeout)

            resultado = s.connect_ex((ip_objetivo, puerto))

            if resultado == 0:
                print(f"Puerto {puerto}: ABIERTO")

                try:
                    banner = s.recv(1024)
                    print(f" Banner: {banner.decode().strip()}")
                except:
                    print(" Banner: No disponible")

            s.close()

        except:
            pass

    print("-" * 50)
    print("Escaneo completado.")


if __name__ == "__main__":
    ip_objetivo = "127.0.0.1"
    puerto_inicio = 1
    puerto_fin = 200

    escanear_puertos(ip_objetivo, puerto_inicio, puerto_fin)
