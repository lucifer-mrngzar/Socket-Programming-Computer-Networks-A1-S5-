import socket

HOST = "0.0.0.0"
PORT = 5001
SERVER_NAME = "Server of Ranveer Gupta"
SERVER_NUMBER = 50

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_socket.bind((HOST, PORT))
server_socket.listen(1)

print("Server is listening on port 5001")

client_socket, client_address = server_socket.accept()

data = client_socket.recv(1024).decode()

client_name, client_number = data.split("|")
client_number = int(client_number)

if client_number < 1 or client_number > 100:
    client_socket.send("INVALID".encode())
    client_socket.close()
    server_socket.close()
    print("Invalid number received. Server terminated.")
else:
    total = client_number + SERVER_NUMBER

    print("Client name:", client_name)
    print("Server name:", SERVER_NAME)
    print("Client number:", client_number)
    print("Server number:", SERVER_NUMBER)
    print("Sum:", total)

    response = SERVER_NAME + "|" + str(SERVER_NUMBER)
    client_socket.send(response.encode())

    client_socket.close()
    server_socket.close()
