import sys
from PyQt6 import QtWidgets, uic, QtGui, QtCore

# 6 Задание
class SmileyPainter(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("Smiley.ui", self)

        self.smiley_color = QtGui.QColor(255, 255, 0)
        self.scale = 1.0

        self.colorButton.clicked.connect(self.choose_color)
        self.scaleSlider.valueChanged.connect(self.update_scale)
        self.draw_smiley()

    def choose_color(self):
        color = QtWidgets.QColorDialog.getColor(self.smiley_color, self, "Выберите цвет смайлика")
        if color.isValid():
            self.smiley_color = color
            self.draw_smiley()

    def update_scale(self, value):
        self.scale = value / 100.0
        self.draw_smiley()

    def draw_smiley(self):
        size = int(300 * self.scale)
        pixmap = QtGui.QPixmap(size, size)
        pixmap.fill(QtCore.Qt.GlobalColor.transparent)

        painter = QtGui.QPainter(pixmap)
        painter.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)

        # Лицо
        painter.setBrush(self.smiley_color)
        painter.setPen(QtGui.QPen(QtCore.Qt.GlobalColor.black, 2))
        painter.drawEllipse(10, 10, size - 20, size - 20)

        # Глаза
        eye_size = int(size * 0.15)
        eye_y = int(size * 0.3)
        painter.setBrush(QtCore.Qt.GlobalColor.black)
        painter.drawEllipse(int(size * 0.3), eye_y, eye_size, eye_size)
        painter.drawEllipse(int(size * 0.7 - eye_size), eye_y, eye_size, eye_size)

        # Улыбка
        smile_x = int(size * 0.2)
        smile_y = int(size * 0.5)
        smile_width = int(size * 0.6)
        smile_height = int(size * 0.3)

        painter.setBrush(QtCore.Qt.GlobalColor.transparent)
        painter.drawArc(smile_x, smile_y, smile_width, smile_height, 0, -180 * 16)

        painter.end()
        self.drawingLabel.setPixmap(pixmap)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = SmileyPainter()
    window.show()
    sys.exit(app.exec())