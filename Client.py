import socket

SERVER_IP = "127.0.0.1"
PORT = 5001
CLIENT_NAME = "Client of Ranveer Gupta"

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((SERVER_IP, PORT))

number = int(input("Enter an integer between 1 and 100: "))

message = CLIENT_NAME + "|" + str(number)
client_socket.send(message.encode())

data = client_socket.recv(1024).decode()

if data == "INVALID":
    print("Server rejected the number and closed the connection.")
else:
    server_name, server_number = data.split("|")
    server_number = int(server_number)
    total = number + server_number

    print("Client name:", CLIENT_NAME)
    print("Server name:", server_name)
    print("Client number:", number)
    print("Server number:", server_number)
    print("Sum:", total)

client_socket.close()
