import sys
import math
from PyQt6 import QtWidgets, uic, QtGui, QtCore
from PyQt6.QtWidgets import QFileDialog, QMessageBox

# 8 Задание
class LSystemRenderer(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.axiom = ""
        self.rules = {}
        self.angle = 90
        self.current_string = ""
        self.current_step = 0
        self.system_name = "Не загружена"
        self.setMinimumSize(600, 500)
        self.setSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding, QtWidgets.QSizePolicy.Policy.Expanding)

    def load_system(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                lines = [line.strip() for line in file.readlines() if line.strip()]

            if len(lines) < 3:
                raise ValueError("Файл должен содержать как минимум 3 строки")

            self.system_name = lines[0]
            divisions = int(lines[1])
            self.angle = 360 / divisions
            self.axiom = lines[2]
            self.rules = {}

            for line in lines[3:]:
                if ' ' in line:
                    parts = line.split(' ', 1)
                    if len(parts) == 2:
                        key, value = parts
                        self.rules[key] = value

            self.current_string = self.axiom
            self.current_step = 0
            self.update()
            return True

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить файл: {str(e)}")
            return False

    def evolve(self, steps):
        if steps == 0:
            self.current_string = self.axiom
        else:
            current = self.axiom
            for _ in range(steps):
                new_string = ""
                for char in current:
                    new_string += self.rules.get(char, char)
                current = new_string
            self.current_string = current

        self.current_step = steps
        self.update()

    def paintEvent(self, event):
        if not self.current_string:
            return

        painter = QtGui.QPainter(self)
        painter.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)

        # Белый фон
        painter.fillRect(self.rect(), QtCore.Qt.GlobalColor.white)

        # Синие линии
        pen = QtGui.QPen(QtGui.QColor(0, 100, 200))
        pen.setWidth(2)
        painter.setPen(pen)

        path = self.calculate_path()
        if path.isEmpty():
            return

        # Масштабирование и центрирование
        bounds = path.boundingRect()
        if bounds.width() == 0 or bounds.height() == 0:
            return

        margin = 20
        scale_x = (self.width() - 2 * margin) / bounds.width()
        scale_y = (self.height() - 2 * margin) / bounds.height()
        scale = min(scale_x, scale_y) * 0.9

        painter.save()
        painter.translate(self.width() / 2, self.height() / 2)
        painter.scale(scale, scale)
        painter.translate(-bounds.center())

        painter.drawPath(path)
        painter.restore()

    def calculate_path(self):
        path = QtGui.QPainterPath()
        x, y = 0, 0
        angle = -90  # Рисуем сверху вниз
        stack = []

        for char in self.current_string:
            if char == 'F':
                new_x = x + math.cos(math.radians(angle)) * 10
                new_y = y + math.sin(math.radians(angle)) * 10
                if path.isEmpty():
                    path.moveTo(x, y)
                path.lineTo(new_x, new_y)
                x, y = new_x, new_y
            elif char == 'f':
                x += math.cos(math.radians(angle)) * 10
                y += math.sin(math.radians(angle)) * 10
                path.moveTo(x, y)
            elif char == '+':
                angle -= self.angle
            elif char == '-':
                angle += self.angle
            elif char == '[':
                stack.append((x, y, angle))
            elif char == ']':
                if stack:
                    x, y, angle = stack.pop()
                    path.moveTo(x, y)

        return path


class LSystem(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi('Lsystem.ui', self)

        # Заменяем на свой виджет
        self.render_widget = self.findChild(QtWidgets.QWidget, 'renderWidget')
        layout = QtWidgets.QVBoxLayout(self.render_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        self.renderer = LSystemRenderer()
        layout.addWidget(self.renderer)

        # Настраиваем соединения
        self.open_button = self.findChild(QtWidgets.QPushButton, 'openButton')
        self.system_label = self.findChild(QtWidgets.QLabel, 'systemLabel')
        self.step_label = self.findChild(QtWidgets.QLabel, 'stepLabel')
        self.step_slider = self.findChild(QtWidgets.QSlider, 'stepSlider')
        self.step_value_label = self.findChild(QtWidgets.QLabel, 'stepValueLabel')

        self.open_button.clicked.connect(self.open_file)
        self.step_slider.valueChanged.connect(self.slider_changed)

        # Начальные значения
        self.step_slider.setValue(0)
        self.update_step_labels(0)

    def open_file(self):
        filename, _ = QFileDialog.getOpenFileName(
            self,
            'Открыть файл L-системы',
            '',
            'Text files (*.txt);;All files (*)'
        )

        if filename:
            if self.renderer.load_system(filename):
                self.system_label.setText(f'Система: {self.renderer.system_name}')
                self.step_slider.setValue(0)
                self.update_step_labels(0)

    def slider_changed(self, value):
        self.renderer.evolve(value)
        self.update_step_labels(value)

    def update_step_labels(self, step):
        self.step_value_label.setText(str(step))
        self.step_label.setText(f'Шаг: {step}')


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = LSystem()
    window.show()
    sys.exit(app.exec())