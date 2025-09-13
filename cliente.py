import socket

# Dirección IP y puerto del servidor
UDP_IP = "127.0.0.1"   # Localhost
UDP_PORT = 5005        # Mismo puerto que el servidor

# Crear el socket UDP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Configurar un tiempo de espera (timeout) para la respuesta
# Evita que el cliente quede bloqueado si el servidor no responde
client_socket.settimeout(3)  # segundos

# Mensaje a enviar
message = "Hola servidor UDP!"
print(f"Enviando mensaje al servidor: {message}")
client_socket.sendto(message.encode(), (UDP_IP, UDP_PORT))

try:
    # Esperar la respuesta del servidor (máx 1024 bytes)
    data, server = client_socket.recvfrom(1024)
    print("Respuesta del servidor:", data.decode())
except socket.timeout:
    # Caso en que el servidor no responde
    print("No hubo respuesta del servidor (posiblemente apagado).")