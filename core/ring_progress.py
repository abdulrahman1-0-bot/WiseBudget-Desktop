from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QPen, QColor

class RingProgress(QWidget):
    def __init__(self, ratio=0.0, size=120, stroke=8, color="#34C759", parent=None):
        super().__init__(parent)
        self.ratio = min(max(ratio, 0.0), 1.0)
        self._size = size
        self.stroke = stroke
        self.color = color
        self.setFixedSize(size, size)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        rect = self.rect().adjusted(self.stroke, self.stroke, -self.stroke, -self.stroke)

        pen = QPen(QColor(255, 255, 255, 15), self.stroke, Qt.SolidLine, Qt.RoundCap)
        painter.setPen(pen)
        painter.drawArc(rect, 0, 360 * 16)

        pen = QPen(QColor(self.color), self.stroke, Qt.SolidLine, Qt.RoundCap)
        painter.setPen(pen)
        span = int(-self.ratio * 360 * 16)
        painter.drawArc(rect, 90 * 16, span)

        painter.end()
