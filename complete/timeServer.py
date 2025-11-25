import time
import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
address = ('', 5000)
s.bind(address)
s.listen(5)
while True:
    print("walit for connection")
    client, addr = s.accept()
    print("cennection", addr)
    client.send(time.ctime(time.time()).encode())
    client.close()
    