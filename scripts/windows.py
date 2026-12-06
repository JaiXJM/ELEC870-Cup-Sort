from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QStyle, QHBoxLayout, QWidget, QPushButton
from scripts.views import PlaceholderView, WebcamView, WebcamSelectorView
from scripts.robot import ServoControlPanel

class CupSortMainWindow(QMainWindow):
    def __init__(self, application_title: str="", width:int = 640, height:int = 480):
        super().__init__()
        self.setWindowTitle(application_title)
        self.width = width
        self.height = height
        self.resize(width, height)
        widget = QWidget()

        # Setup layouts
        v_div_r = QVBoxLayout()
        v_div_l = QVBoxLayout()
        h_div = QHBoxLayout()
        refresh_div = QHBoxLayout()

        # Setup Widgets
        image_view = WebcamView(0)
        image_menu = WebcamSelectorView(0)
        image_refresh = QPushButton()
        image_refresh.setIcon(
            widget.style().standardIcon(
                QStyle.StandardPixmap.SP_BrowserReload
            )
        )
        image_refresh.setFixedWidth(2*image_refresh.iconSize().width())

        control_1 = ServoControlPanel(17, "Robot Base")
        control_2 = ServoControlPanel(12, "Robot Link 1")
        control_3 = ServoControlPanel(13, "Robot Link 2")
        control_4 = ServoControlPanel(18, "Robot Link 3")
        control_5 = ServoControlPanel(19, "Robot End Effector")

        # Connect signals & slots
        image_menu.currentIndexChanged.connect(image_view.change_capture)
        image_refresh.clicked.connect(image_menu.refresh) #TODO: Fix this. causes segfault atm.

        # Set up layouts
        refresh_div.addWidget(image_refresh)
        refresh_div.addWidget(image_menu)

        v_div_r.addWidget(control_1)
        v_div_r.addWidget(control_2)
        v_div_r.addWidget(control_3)
        v_div_r.addWidget(control_4)
        v_div_r.addWidget(control_5)

        v_div_l.addWidget(image_view)
        v_div_l.addLayout(refresh_div)

        h_div.addLayout(v_div_l)
        h_div.addLayout(v_div_r)

        # Finalize main widget
        widget.setLayout(h_div)
        self.setCentralWidget(widget)
        pass
pass

class CupSortFeedbackWindow(QWidget):
    def __init__(self, application_title:str):
        super().__init__()
        self.setWindowTitle(application_title)
        
    pass
pass