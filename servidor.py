import socket

# Dirección IP y puerto donde escuchará el servidor
UDP_IP = "127.0.0.1"   # Localhost (solo disponible en la misma máquina)
UDP_PORT = 5005        # Puerto de escucha (puede cambiarse si está ocupado)

# Crear el socket UDP (AF_INET = IPv4, SOCK_DGRAM = UDP)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Asociar el socket a la IP y puerto
server_socket.bind((UDP_IP, UDP_PORT))

print(f"Servidor UDP escuchando en {UDP_IP}:{UDP_PORT}")

# Bucle infinito para recibir mensajes
while True:
    # Esperar la llegada de un datagrama (máx 1024 bytes)
    data, addr = server_socket.recvfrom(1024)

    # Mostrar el mensaje y la dirección del cliente (IP, puerto)
    print(f"Mensaje recibido de {addr}: {data.decode()}")

    # Responder al cliente con un mensaje de confirmación
    respuesta = "Mensaje recibido"
    server_socket.sendto(respuesta.encode(), addr)