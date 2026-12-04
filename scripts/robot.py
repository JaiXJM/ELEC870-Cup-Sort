from gpiozero import AngularServo

##################### Servo Setup Helper ################
createServo  = lambda pin: AngularServo(
    pin,
    min_angle = 0,
    max_angle = 180
)

class RobotControl():
    def __init__(self):
        pass