import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog
from PyQt6.QtGui import QPixmap, QImage, QTransform
from PyQt6.uic import loadUi

# 3 Задание
class Color(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi("Color.ui", self)
        self.pixmap = None
        self.original_pixmap = None
        self.setup_ui()
        self.load_image()

    def setup_ui(self):
        self.channelCombo.currentTextChanged.connect(self.update_image)
        self.leftBtn.clicked.connect(self.rotate_left)
        self.rightBtn.clicked.connect(self.rotate_right)

    def load_image(self):
        filepath, _ = QFileDialog.getOpenFileName(self, "Выберите изображение")
        if filepath:
            self.original_pixmap = QPixmap(filepath)
            # Обрезаем до квадрата
            size = min(self.original_pixmap.width(), self.original_pixmap.height())
            self.pixmap = self.original_pixmap.copy(0, 0, size, size).scaled(400, 400)
            self.update_image()
        else:
            self.close()

    def update_image(self):
        if not self.pixmap: return

        image = self.pixmap.toImage()
        channel = self.channelCombo.currentText()

        # Обрабатываем цветовые каналы
        for y in range(image.height()):
            for x in range(image.width()):
                color = image.pixelColor(x, y)
                if channel == "Только красный":
                    image.setPixelColor(x, y, color.fromRgb(color.red(), 0, 0))
                elif channel == "Только зеленый":
                    image.setPixelColor(x, y, color.fromRgb(0, color.green(), 0))
                elif channel == "Только синий":
                    image.setPixelColor(x, y, color.fromRgb(0, 0, color.blue()))

        self.imageLabel.setPixmap(QPixmap.fromImage(image))

    def rotate_left(self):
        if self.pixmap:
            transform = QTransform().rotate(-90)
            self.pixmap = self.pixmap.transformed(transform)
            self.update_image()

    def rotate_right(self):
        if self.pixmap:
            transform = QTransform().rotate(90)
            self.pixmap = self.pixmap.transformed(transform)
            self.update_image()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Color()
    window.show()
    sys.exit(app.exec())