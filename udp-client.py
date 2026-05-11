import socket

# Cria socket UDP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Dados do servidor
server_address = ('localhost', 6789)

try:
    while True:
        mensagem = input("Digite uma mensagem: ")

        if mensagem.lower() == "sair":
            break

        # Envia mensagem
        client_socket.sendto(mensagem.encode(), server_address)

        # Recebe resposta
        data, server = client_socket.recvfrom(1024)

        print("Resposta do servidor:", data.decode())

finally:
    client_socket.close()