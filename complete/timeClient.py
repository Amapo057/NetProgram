import socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

address = ("localhost", 5000)
sock.connect((address))
print("now time: ", sock.recv(1024).decode())