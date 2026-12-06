try:
    from gpiozero import AngularServo
except ImportError:
    class AngularServo():
        def __init__(self, pin:int, min_angle, max_angle, initial_angle, min_pulse_width, max_pulse_width):
            self.angle = initial_angle

from PySide6.QtWidgets import QVBoxLayout, QHBoxLayout, QWidget, QSpinBox, QLabel, QPushButton, QComboBox
from PySide6.QtCore import Slot
import json

BUTTON_PADDING = 12

"""ServoControlPanel
    Controls 
"""
class ServoControlPanel(QWidget):
    def __init__(self, pin:int, identifier:str = "", limit_min:int = 0, limit_max:int = 180, min_angle:int = 0, max_angle:int=180, default_angle:int=90, parent=None):
        super().__init__()
        self.setFixedHeight(80)

        self.layout = QVBoxLayout()
        self.layout.addWidget(QLabel(identifier))

        self.nested_layout = QHBoxLayout()
        self.spinbox = ServoSpinBox(pin, limit_min, limit_max, min_angle, max_angle, default_angle)
        self.nested_layout.addWidget(self.spinbox)
        self.button_plus = QPushButton("+10")
        self.button_plus.setFixedWidth(self.button_plus.fontMetrics().horizontalAdvance("+10") + BUTTON_PADDING)
        self.button_minus = QPushButton("-10")
        self.button_minus.setFixedWidth(self.button_minus.fontMetrics().horizontalAdvance("+10") + BUTTON_PADDING)
        self.nested_layout.addWidget(self.button_minus)
        self.nested_layout.addWidget(self.button_plus)

        self.button_plus.clicked.connect(self.spinbox.addTen)
        self.button_minus.clicked.connect(self.spinbox.subTen)

        self.layout.addLayout(self.nested_layout)
        self.setLayout(self.layout)


class ServoSpinBox(QSpinBox):
    def __init__(self, pin:int, limit_min:int, limit_max:int, min_angle:int, max_angle:int, default_angle:int):
        super().__init__()
        self.servo = AngularServo(pin, min_angle = min_angle, max_angle = max_angle, initial_angle = default_angle, min_pulse_width=0.0005, max_pulse_width=0.0025)
        self.setMaximum(min(limit_max, max_angle))
        self.setMinimum(max(limit_min, min_angle))
        self.valueChanged.connect(self.on_change)

    def on_change(self, value):
        self.servo.angle = value

    @Slot(int)
    def adjustValue(self, change:int):
        self.setValue(max(min(self.value() + change, self.maximum()), self.minimum()))

    @Slot()
    def addTen(self):
        self.adjustValue(10)

    @Slot()
    def subTen(self):
        self.adjustValue(-10)

class FeedbackSelectorView(QComboBox):
    def __init__(self, json_path:str):
        super().__init__()
        with open(json_path, "r", encoding="utf-8") as file:
            self.data = json.load(file)
        
        pass

    pass