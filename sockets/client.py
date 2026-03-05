import socket

client = socket.socket()

client.connect(('127.0.0.1', 5700))

username = input("Username: ")
client.send(username.encode())