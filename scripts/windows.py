from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QHBoxLayout, QWidget
from scripts.views import PlaceholderView, WebcamView

class CSMainWindow(QMainWindow):
    def __init__(self, ApplicationTitle: str="", width:int = 640, height:int = 480):
        super().__init__()
        self.setWindowTitle(ApplicationTitle)
        self.width = width
        self.height = height
        self.resize(width, height)

        v_div = QVBoxLayout()
        h_div = QHBoxLayout()

        image_view = WebcamView(0)
        control_1 = PlaceholderView("CONTROL_1")
        control_2 = PlaceholderView("CONTROL_2")

        v_div.addWidget(control_1)
        v_div.addWidget(control_2)
        h_div.addWidget(image_view)
        h_div.addLayout(v_div)

        widget = QWidget()
        widget.setLayout(h_div)
        self.setCentralWidget(widget)
        pass
pass