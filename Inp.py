import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from PyQt6.uic import loadUi

# 1 Задание
class Inp(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi('Inp.ui', self)

        self.loadButton.clicked.connect(self.load_file)
        self.saveButton.clicked.connect(self.save_results)

        self.min_value = None
        self.max_value = None
        self.avg_value = None

        self.minValue.setReadOnly(True)
        self.maxValue.setReadOnly(True)
        self.avgValue.setReadOnly(True)

    def load_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Выберите файл", "", "Текстовые файлы (*.txt)")

        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    numbers = []
                    for line in file:
                        for word in line.split():
                            try:
                                num = float(word)
                                numbers.append(num)
                            except ValueError:
                                pass

                if numbers:
                    self.min_value = min(numbers)
                    self.max_value = max(numbers)
                    self.avg_value = sum(numbers) / len(numbers)

                    self.minValue.setText(str(self.min_value))
                    self.maxValue.setText(str(self.max_value))
                    self.avgValue.setText(f"{self.avg_value:.2f}")
                else:
                    QMessageBox.warning(self, "Ошибка", "Файл не содержит чисел")

            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось прочитать файл: {str(e)}")

    def save_results(self):
        if self.min_value is None:
            QMessageBox.warning(self, "Ошибка", "Сначала загрузите файл")
            return

        file_path, _ = QFileDialog.getSaveFileName(self, "Сохранить результаты", "", "Текстовые файлы (*.txt)")

        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(f"Минимальное значение: {self.min_value}\n")
                    file.write(f"Максимальное значение: {self.max_value}\n")
                    file.write(f"Среднее значение: {self.avg_value:.2f}\n")

                QMessageBox.information(self, "Успех", "Результаты сохранены")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить файл: {str(e)}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Inp()
    window.show()
    sys.exit(app.exec())