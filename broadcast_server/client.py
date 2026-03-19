from socket import socket, AF_INET, SOCK_STREAM 
from threading import Thread 


def read_thread(soc):
    while True:
        message_bytes = soc.recv(1024)
        print(message_bytes.decode('utf-8'))


client = socket(AF_INET, SOCK_STREAM)
client.connect(('127.0.0.1', 5020))

username = input("Username: ")
client.send(username.encode())

th = Thread(target=read_thread, args=(client,))
th.start()

while True:
    message = input("Message: ")
    client.send(message.encode())