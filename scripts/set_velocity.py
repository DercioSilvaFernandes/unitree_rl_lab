import socket
import time

ADDR = ("127.0.0.1", 15001)

def send(msg):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.sendto(msg.encode(), ADDR)
    s.close()

print("Trigger FixStand → Velocity")

send("rb=1")
time.sleep(0.1)

send("x=1")
time.sleep(0.15)
send("x=0")

time.sleep(0.1)
send("rb=0")
