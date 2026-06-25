#!/usr/bin/env pybricks-micropython

from pybricks.ev3devices import Motor
from pybricks.parameters import Port, Direction
from pybricks.tools import wait

# Initialize motors
conveyorMotor = Motor(Port.A)
print("Conveyor motor OK")
# The drive motors are mirrored, so reverse one side.
rightMotor = Motor(Port.C, Direction.CLOCKWISE)
print("Right motor OK")
leftMotor = Motor(Port.D, Direction.CLOCKWISE)
print("Left motor OK")

def drive_forward():
    rightMotor.run(300)
    leftMotor.run(300)

def drive_backward():
    rightMotor.run(-300)
    leftMotor.run(-300)

def turn_left():
    rightMotor.run(-80)
    leftMotor.run(80)

def turn_right():
    rightMotor.run(80)
    leftMotor.run(-80)

def stop_drive():
    rightMotor.stop()
    leftMotor.stop()
