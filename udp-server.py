import socket

# Cria socket UDP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Define host e porta
server_address = ('localhost', 6789)

# Associa socket à porta
server_socket.bind(server_address)

print("Servidor UDP iniciado na porta 6789...")

while True:
    # Buffer de 1024 bytes
    data, client_address = server_socket.recvfrom(1024)

    mensagem = data.decode()

    print(f"Mensagem recebida: {mensagem}")
    print(f"Cliente: {client_address}")

    # Envia resposta de volta
    server_socket.sendto(data, client_address)