import socket

port = 2500
address = ("172.21.164.147", port)
BUFSIZE = 1024

try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(address)
    while True:
        msg = input("to send: ")
        s.send(msg.encode())
        data = s.recv(BUFSIZE)
        print(f"receive: {data.decode()}")
except Exception as e:
    print(e)
    