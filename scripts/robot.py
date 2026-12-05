from gpiozero import AngularServo
from PySide6.QtWidgets import QVBoxLayout, QWidget, QSpinBox, QLabel


"""ServoControlPanel
    Controls 
"""
class ServoControlPanel(QWidget):
    def __init__(self, pin:int, identifier:str = "", limit_min:int = 0, limit_max:int = 180, min_angle:int = 0, max_angle:int=180, default_angle:int=90, parent=None):
        super().__init__()
        self.setFixedHeight(80)

        layout = QVBoxLayout()
        layout.addWidget(QLabel(identifier))
        layout.addWidget(ServoSpinBox(pin, limit_min, limit_max, min_angle, max_angle, default_angle))

        self.setLayout(layout)


class ServoSpinBox(QSpinBox):
    def __init__(self, pin:int, limit_min:int, limit_max:int, min_angle:int, max_angle:int, default_angle:int):
        super().__init__()
        self.servo = AngularServo(pin, min_angle = min_angle, max_angle = max_angle, initial_angle = default_angle, min_pulse_width=0.0005, max_pulse_width=0.0025)
        self.setMaximum(min(limit_max, max_angle))
        self.setMinimum(max(limit_min, min_angle))
        self.valueChanged.connect(self.on_change)

    def on_change(self, value):
        self.servo.angle = value