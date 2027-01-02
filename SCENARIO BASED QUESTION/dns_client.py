import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
while True:
    name = input("Domain (or exit): ")
    if name == "exit": break
    s.sendto(name.encode(), ("127.0.0.1", 7000))
    print("IP:", s.recvfrom(1024)[0].decode())