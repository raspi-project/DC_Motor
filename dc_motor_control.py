import RPi.GPIO as GPIO
import time

# Pin configuration
IN_A = 17
IN_B = 18
IN_C = 22
IN_D = 23

GPIO.setmode(GPIO.BCM)

GPIO.setup(IN_A, GPIO.OUT)
GPIO.setup(IN_B, GPIO.OUT)
GPIO.setup(IN_C, GPIO.OUT)
GPIO.setup(IN_D, GPIO.OUT)

def stop():
    GPIO.output(IN_A, GPIO.LOW)
    GPIO.output(IN_B, GPIO.LOW)
    GPIO.output(IN_C, GPIO.LOW)
    GPIO.output(IN_D, GPIO.LOW)

def forward():
    GPIO.output(IN_A, GPIO.HIGH)
    GPIO.output(IN_B, GPIO.LOW)
    GPIO.output(IN_C, GPIO.HIGH)
    GPIO.output(IN_D, GPIO.LOW)

def backward():
    GPIO.output(IN_A, GPIO.LOW)
    GPIO.output(IN_B, GPIO.HIGH)
    GPIO.output(IN_C, GPIO.LOW)
    GPIO.output(IN_D, GPIO.HIGH)

def left():
    GPIO.output(IN_A, GPIO.LOW)
    GPIO.output(IN_B, GPIO.HIGH)
    GPIO.output(IN_C, GPIO.HIGH)
    GPIO.output(IN_D, GPIO.LOW)

def right():
    GPIO.output(IN_A, GPIO.HIGH)
    GPIO.output(IN_B, GPIO.LOW)
    GPIO.output(IN_C, GPIO.LOW)
    GPIO.output(IN_D, GPIO.HIGH)

try:
    while True:
        cmd = input("Enter command (f/b/l/r/s): ").lower()

        if cmd == 'f':
            forward()
        elif cmd == 'b':
            backward()
        elif cmd == 'l':
            left()
        elif cmd == 'r':
            right()
        elif cmd == 's':
            stop()
        else:
            print("Invalid command")

except KeyboardInterrupt:
    pass

finally:
    stop()
    GPIO.cleanup()
