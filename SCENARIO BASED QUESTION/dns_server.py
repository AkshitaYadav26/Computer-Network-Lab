import socket
records = {
    "student.school.local": "192.168.2.10",
    "faculty.school.local": "192.168.2.11",
    "library.school.local": "192.168.2.12",
    "attendance.school.local": "192.168.2.13",
    "results.school.local": "192.168.2.14"
}
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", 7000))
print("DNS server running...")
while True:
    data, addr = s.recvfrom(1024)
    name = data.decode().strip().lower()
    ip = records.get(name, "Domain not found")
    print("Domain received:", name)
    print("IP address:", ip)
    s.sendto(ip.encode(), addr)