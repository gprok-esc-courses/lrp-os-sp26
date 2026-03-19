from socket import socket, AF_INET, SOCK_STREAM 
from threading import Thread 

def client_thread(conn):
    username_bytes = conn.recv(1024)
    username = username_bytes.decode('utf-8')
    print(f"{username} joined.")
    clients.append([conn, username])

    while True:
        message_bytes = conn.recv(1024)
        message = message_bytes.decode('utf-8')
        message = f"{username}: {message}"
        for client in clients:
            if client[0] != conn:
                client[0].send(message.encode())



server = socket(AF_INET, SOCK_STREAM)
server.bind(('127.0.0.1', 5020))

server.listen()
print("Server started ...")

clients = []

while True:
    conn, addr = server.accept()
    print(f"Connection from {addr}")

    th = Thread(target=client_thread, args=(conn,))
    th.start()

