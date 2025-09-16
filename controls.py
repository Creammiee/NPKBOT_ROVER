from adafruit_servokit import ServoKit
import RPi.GPIO as GPIO

# ---------------- MOTOR DRIVER ----------------
class MotorController:
    def __init__(self, in1=17, in2=27, ena=22, in3=23, in4=24, enb=25):
        GPIO.setmode(GPIO.BCM)
        self.IN1, self.IN2, self.ENA = in1, in2, ena
        self.IN3, self.IN4, self.ENB = in3, in4, enb

        for pin in [in1, in2, ena, in3, in4, enb]:
            GPIO.setup(pin, GPIO.OUT)

        self.pwmA = GPIO.PWM(self.ENA, 1000)
        self.pwmB = GPIO.PWM(self.ENB, 1000)
        self.pwmA.start(0)
        self.pwmB.start(0)

    def forward(self, speed=0.7):
        GPIO.output(self.IN1, 1)
        GPIO.output(self.IN2, 0)
        GPIO.output(self.IN3, 1)
        GPIO.output(self.IN4, 0)
        self.pwmA.ChangeDutyCycle(speed * 100)
        self.pwmB.ChangeDutyCycle(speed * 100)

    def backward(self, speed=0.7):
        GPIO.output(self.IN1, 0)
        GPIO.output(self.IN2, 1)
        GPIO.output(self.IN3, 0)
        GPIO.output(self.IN4, 1)
        self.pwmA.ChangeDutyCycle(speed * 100)
        self.pwmB.ChangeDutyCycle(speed * 100)

    def left(self, speed=0.7):
        GPIO.output(self.IN1, 0)
        GPIO.output(self.IN2, 1)
        GPIO.output(self.IN3, 1)
        GPIO.output(self.IN4, 0)
        self.pwmA.ChangeDutyCycle(speed * 100)
        self.pwmB.ChangeDutyCycle(speed * 100)

    def right(self, speed=0.7):
        GPIO.output(self.IN1, 1)
        GPIO.output(self.IN2, 0)
        GPIO.output(self.IN3, 0)
        GPIO.output(self.IN4, 1)
        self.pwmA.ChangeDutyCycle(speed * 100)
        self.pwmB.ChangeDutyCycle(speed * 100)

    def stop(self):
        GPIO.output(self.IN1, 0)
        GPIO.output(self.IN2, 0)
        GPIO.output(self.IN3, 0)
        GPIO.output(self.IN4, 0)
        self.pwmA.ChangeDutyCycle(0)
        self.pwmB.ChangeDutyCycle(0)

# ---------------- SERVO HAT ----------------
class ServoController:
    def __init__(self, channels=16):
        self.kit = ServoKit(channels=channels)

    def set_angle(self, channel, angle):
        """Move servo channel to angle (0–180°)."""
        self.kit.servo[channel].angle = angle
