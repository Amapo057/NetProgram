import socket
port = 5000
address = ("172.21.164.147", port)

BUFFSIZE = 1024

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(address)

while True:
    msg = input("input message: ")
    s.send(msg.encode())
    data = s.recv(BUFFSIZE)
    print("recive message: %s" %data.decode())