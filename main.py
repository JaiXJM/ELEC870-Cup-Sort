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
from scripts.windows import CupSortMainWindow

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



################## Application ################## 
# Application Startup
application = QApplication(sys.argv)
window = CupSortMainWindow(ApplicationTitle=APPLICATION_TITLE, 
                      width=MAX_WIDTH, 
                      height=MAX_HEIGHT
                      )
window.show()
application.exec()