#!/usr/bin/env python3
import socket, time

ADDR = ("127.0.0.1",15001)

def send(msg):
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    s.sendto(msg.encode(),ADDR)
    s.close()

def tap(btn):
    send(f"{btn}=1")
    time.sleep(0.15)
    send(f"{btn}=0")

print("Trigger FixStand")

send("lt=1")
time.sleep(0.2)
tap("up")
time.sleep(0.2)
send("lt=0")
