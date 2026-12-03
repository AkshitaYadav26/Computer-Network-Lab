import socket

#create a TCP socket
server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

#server ip address and port number 
HOST="127.0.0.1"
PORT=5000 

#bind socket to adddress
server_socket.bind((HOST, PORT))

# Listen for client connections
server_socket.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:
    client_socket,address=server_socket.accept()

    print("Connected to:",address)

    domain=client_socket.recv(1024).decode()
    print("Received domain:",domain)
    try:
        ip_address=socket.gethostbyname(domain)
    except socket.gaierror:
        ip_address="Domain name not found"

    client_socket.send(ip_address.encode())

    print("IP Address:",ip_address)

    client_socket.close()


# ----Output-----
# Step 1: Execute the Server Program
# Run dns_server.py first.

# DNS Server is running...
# Waiting for client connection...
# Connected to: ('127.0.0.1', 54321)
# Received domain: google.com
# IP Address: 142.250.183.14