#!/usr/local/bin/python3

import socket
import sys
import pygame

ipAddress = "172.20.10.9"
port = 12345

if len(sys.argv) > 2:
    print("Usage: python3 client.py [IP-addr-of-robot]")
    sys.exit(1)
elif len(sys.argv) == 2:
    ipAddress = sys.argv[1]

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
clientSocket.settimeout(5)
clientSocket.connect((ipAddress, port))

pygame.init()
screen = pygame.display.set_mode((400, 200))
pygame.display.set_caption("EV3 Keyboard Control")

held = set()
last_sent = None

def choose_command(keys):
    if pygame.K_i in keys and pygame.K_j in keys:
        return b"j"
    if pygame.K_i in keys and pygame.K_l in keys:
        return b"l"
    if pygame.K_k in keys and pygame.K_j in keys:
        return b"j"
    if pygame.K_k in keys and pygame.K_l in keys:
        return b"l"
    if pygame.K_i in keys:
        return b"i"
    if pygame.K_k in keys:
        return b"k"
    if pygame.K_j in keys:
        return b"j"
    if pygame.K_l in keys:
        return b"l"
    if pygame.K_z in keys:
        return b"z"
    if pygame.K_x in keys:
        return b"x"
    return b"s"

running = True

try:
    while running:
        changed = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                clientSocket.sendall(b"q")
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    clientSocket.sendall(b"q")
                    running = False
                elif event.key in (pygame.K_i, pygame.K_j, pygame.K_k, pygame.K_l, pygame.K_z, pygame.K_x):
                    held.add(event.key)
                    changed = True

            elif event.type == pygame.KEYUP:
                if event.key in held:
                    held.remove(event.key)
                    changed = True

        if changed:
            cmd = choose_command(held)
            if cmd != last_sent:
                clientSocket.sendall(cmd)
                last_sent = cmd

finally:
    clientSocket.close()
    pygame.quit()
