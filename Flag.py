import sys
import random
from PyQt6.QtWidgets import QApplication, QMainWindow, QInputDialog
from PyQt6.QtGui import QPixmap, QPainter, QColor
from PyQt6.uic import loadUi

# 5 Задание
class FlagGenerator(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi("Flag.ui", self)
        self.generateButton.clicked.connect(self.create_flag)
        self.create_flag()

    def create_flag(self):
        colors_count, ok = QInputDialog.getInt(self, "Генератор флагов", "Введите число от 2 до 10:", 3, 2, 10)
        if ok:
            pixmap = QPixmap(300, 200)
            painter = QPainter(pixmap)
            stripe_height = 200 // colors_count
            # Полосы флага
            for i in range(colors_count):
                color = QColor(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
                painter.fillRect(0, i * stripe_height, 300, stripe_height, color)

            painter.end()
            self.imageLabel.setPixmap(pixmap)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FlagGenerator()
    window.show()
    sys.exit(app.exec())