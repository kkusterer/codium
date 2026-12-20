import socket
#port number needs to be same as the other sides server
#host number needs to be same as other sides server ip address
port,host = 9997, '10.116.0.86'
try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))
except (ConnectionRefusedError, TimeoutError, OSError):
    print("Error: Could not connect to the server.")
    exit(1)
while True:
    message_to_server = input("You: ")
    if message_to_server == 'exit':
        break
    client_socket.send(message_to_server.encode())
    response_from_server = client_socket.recv(1023).decode()
    #print(f"Server: {response_from_server}")
client_socket.close()