#!/usr/bin/env python3
import socket
import time

ADDR = ("127.0.0.1", 15001)

def send(msg: str):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.sendto(msg.encode(), ADDR)
    s.close()

def tap(btn: str):
    send(f"tap {btn}")

# ---- Trigger Mimic_Gangnam_Style ----
# Condition: LT(2s) + left.on_pressed

print("Holding LT...")

# Hold LT trigger
send("hold LT 1.0")

# Wait ~2 seconds
time.sleep(2.1)

print("Pressing LEFT")

# Tap left while LT is still held
tap("left")

# Give FSM time to detect
time.sleep(0.2)

# Release LT
send("hold LT 0")

print("Mimic_Gangnam_Style trigger sent")
