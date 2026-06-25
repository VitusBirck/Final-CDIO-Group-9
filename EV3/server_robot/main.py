#!/usr/bin/env pybricks-micropython

from pybricks import ev3brick as brick
from pybricks.parameters import (Color, ImageFile)
from pybricks.tools import print, wait, StopWatch

import socket

# Import robot actions
import robot_actions

# Initialize socket
s = socket.socket()
print("Socket successfully created")

port = 12345

s.bind(('0.0.0.0', port))
print("socket bound to {}".format(port))

s.listen(5)
print("socket is listening")

connect, addr = s.accept()
print("Got connection from {}".format(addr))
connect.settimeout(0.02)

# Conveyor Settings
conveyorForwardSpeed = 80
conveyorReverseSpeed = -200
conveyorDirection = 1

try:
    while True:
        decodedStr = ""
        try:
            rawByte = connect.recv(1)
            if rawByte:
                print("Client sent: {}".format(rawByte))
                decodedStr = rawByte.decode('utf-8')
                print("Decoded str: {}".format(decodedStr))
        except OSError:
            pass

        # Run conveyor continuously
        if conveyorDirection < 0:
            robot_actions.conveyorMotor.run(conveyorReverseSpeed)
        else:
            robot_actions.conveyorMotor.run(conveyorForwardSpeed)

        # Process commands
        if decodedStr == "q":
            print("Client is done!")
            break
        elif decodedStr == "k":
            brick.display.image(ImageFile.UP)
            brick.light(Color.GREEN)
            robot_actions.drive_forward()
        elif decodedStr == "i":
            brick.display.image(ImageFile.DOWN)
            brick.light(Color.ORANGE)
            robot_actions.drive_backward()
        elif decodedStr == "j":
            brick.display.image(ImageFile.MIDDLE_LEFT)
            brick.light(Color.YELLOW)
            robot_actions.turn_left()
        elif decodedStr == "l":
            brick.display.image(ImageFile.MIDDLE_RIGHT)
            brick.light(Color.YELLOW)
            robot_actions.turn_right()
        elif decodedStr == "x":
            conveyorDirection = -1 * conveyorDirection
            brick.display.image(ImageFile.NO)
            brick.light(Color.RED)
            robot_actions.stop_drive()
        elif decodedStr == "s":
            brick.display.image(ImageFile.NO)
            brick.light(Color.RED)
            robot_actions.stop_drive()

        # Small delay to prevent CPU hogging
        wait(10)

finally:
    # Close connection with laptop
    connect.close()
    robot_actions.stop_drive()
    print("Robot stopped and connection closed")