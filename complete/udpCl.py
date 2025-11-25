import socket
BUFFSIZE = 1024
port = 2500

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

msg = input("input comment: ")
# 172.21.164.147
sock.sendto(msg.encode(), ('172.21.164.147', port))
data, addr = sock.recvfrom(BUFFSIZE)
print("Server says: ", data.decode())

