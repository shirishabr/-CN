
from socket import *

serverPort = 12000

serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(("127.0.0.1", serverPort))

print("The server is ready to receive")

while True:
    sentence, clientAddress = serverSocket.recvfrom(2048)
    filename = sentence.decode()

    try:
        file = open(filename, "r")
        l = file.read(2048)
        serverSocket.sendto(l.encode(), clientAddress)
        file.close()
    except FileNotFoundError:
        serverSocket.sendto("File not found".encode(), clientAddress)

    print("Sent back to client")
