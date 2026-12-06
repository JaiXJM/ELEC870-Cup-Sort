from PySide6.QtCore import Qt, QTimer, Slot
from PySide6.QtGui import QPixmap, QPainter, QPen, QImage, QColorConstants, QFont
from PySide6.QtWidgets import QLabel, QComboBox
import numpy as np
import cv2


MISSING_TEXTURE_PATH = "assets/default.png"
TIMER_INTERVAL_MS = 33
# Conversion Table:
# 20 FPS = 50 ms
# 30 FPS = ~33 ms
# 40 FPS = 25 ms
# 50 FPS = 20 ms
# 60 FPS = ~16 ms
# 200 FPS = 5 ms
CHECKED_CAMERAS = 10

class PlaceholderView(QLabel):
    def __init__(self, text):
        super().__init__()

        img = QImage(MISSING_TEXTURE_PATH)
        painter = QPainter(img)
        painter.setPen(QPen(QColorConstants.White))
        painter.setFont(QFont("Arial", 30))
        painter.drawText(img.rect(), Qt.AlignmentFlag.AlignCenter, text)
        painter.end()
        self.setPixmap(QPixmap.fromImage(img).scaled(200,200))
        self.setScaledContents(True)

class WebcamView(QLabel):
    def __init__(self, webcam_id:int = 0):
        super().__init__()

        self.capture = cv2.VideoCapture(webcam_id)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh)
        self.timer.start(TIMER_INTERVAL_MS)

        self.refresh()

    def refresh(self):
        ret, frame = self.capture.read()
        if ret:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb_frame.shape
            bytes_per_line = ch * w

            qt_image = QImage(rgb_frame.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
            self.setPixmap(QPixmap.fromImage(qt_image).scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            ))
        else:
            img = QImage(MISSING_TEXTURE_PATH)
            painter = QPainter(img)
            painter.setPen(QPen(QColorConstants.White))
            painter.setFont(QFont("Arial", 20))
            painter.drawText(
                img.rect(), 
                Qt.AlignmentFlag.AlignCenter, "Initializing..."
            )
            painter.end()
            self.setPixmap(QPixmap.fromImage(img).scaled(
                self.size(), 
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            ))
        pass
    @Slot(int)
    def change_capture(self, id:int):
        self.capture.release()
        self.capture = cv2.VideoCapture(id)

class WebcamSelectorView(QComboBox):
    def __init__(self, default_webcam_id:int=0):
        super().__init__()
        self.intialize()

    def intialize(self):
        for idx in range(CHECKED_CAMERAS):
            capture = cv2.VideoCapture(idx)
            if capture.isOpened():
                ret, _ = capture.read()
                if ret:
                    self.addItem(f"{idx}: Ready")
                else:
                    self.addItem(f"{idx}: Connection Error")
                capture.release()
            else:
                self.addItem(f"{idx}: No Camera Connected")
    @Slot()
    def refresh(self):
        for idx in range(CHECKED_CAMERAS):
            capture = cv2.VideoCapture(idx)
            if capture.isOpened():
                ret, _ = capture.read()
                if ret:
                    self.setItemText(idx, f"{idx}: Ready")
                else:
                    self.setItemText(idx, f"{idx}: Connection Error")
                capture.release()
            else:
                self.setItemText(idx, f"{idx}: No Camera Connected")



