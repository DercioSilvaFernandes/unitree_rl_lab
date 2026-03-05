#!/usr/bin/env python3
import socket
import time

ADDR = ("127.0.0.1", 15001)

def send(msg: str):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.sendto(msg.encode(), ADDR)
    s.close()

def tap(btn: str, t: float = 0.12):
    send(f"{btn}=1")
    time.sleep(t)
    send(f"{btn}=0")

# ---- Minimal transition: RB + Y ----

# Make sure everything is released
send("rt=0 y=0")

# Hold RB
send("rt=1")
time.sleep(0.15)

# Press X
tap("y")

# Release RB
time.sleep(0.15)
send("rt=0")

print("VelocityV1 trigger sent")
