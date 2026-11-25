################## Imports ################## 
GUI_ONLY = True
import sys
# Servo Control
if not GUI_ONLY:
    from gpiozero import AngularServo

# Application 
from PySide6.QtCore import QSize
from PySide6.QtWidgets import QApplication, QWidget, QMainWindow, QVBoxLayout, QHBoxLayout
# Other Files
from scripts.windows import CSMainWindow

################## Config ################## 
# Application Compile-Time Settings
APPLICATION_TITLE = "Cup Sort V1.0.0" 
MAX_WIDTH = 200
MAX_HEIGHT = 200

# GPIO Pinout Settings
BASE_PIN = 18 # Base
L1_PIN = 19 # First Intermediate
L2_PIN = 20 # Second Intermediate
L3_PIN = 21 # Third Intermediate
EE_PIN = 22 # End Effector

################## Servo Setup ################## 
# Servo Setup
if not GUI_ONLY:
    createServo  = lambda pin: AngularServo(
        pin,
        min_angle = 0,
        max_angle = 180
    )

    base_servo = createServo(BASE_PIN)
    l1_servo = createServo(L1_PIN)
    l2_servo = createServo(L2_PIN)
    l3_servo = createServo(L3_PIN)
    ee_servo = createServo(EE_PIN)

################## Application ################## 
# Application Startup
application = QApplication(sys.argv)
window = CSMainWindow()
window.show()
application.exec()