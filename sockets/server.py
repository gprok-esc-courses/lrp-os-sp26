import socket

server = socket.socket()
server.bind(('127.0.0.1', 5700))

server.listen()
print("Server started of port 5700")

while True:
    conn, addr = server.accept()
    print(f"Connection request from {addr}")

    username_bytes = conn.recv(1024)
    username = username_bytes.decode('utf-8')
    print(f"{username} joined.")
