import sys
from PyQt6 import QtWidgets, uic
from PyQt6.QtWidgets import QFileDialog, QMessageBox

# 2 Задание
class TextEditor(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("Redactor.ui", self)
        self.current_file = None

        # Подключаем кнопки
        self.newButton.clicked.connect(self.new_file)
        self.openButton.clicked.connect(self.open_file)
        self.saveButton.clicked.connect(self.save_file)

    def new_file(self):
        self.textEdit.clear()
        self.current_file = None
        self.setWindowTitle("Текстовый редактор")

    def open_file(self):
        filepath, _ = QFileDialog.getOpenFileName(self, "Открыть файл")
        if filepath:
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    self.textEdit.setText(f.read())
                self.current_file = filepath
                self.setWindowTitle(f"Текстовый редактор - {filepath}")
            except Exception as e:
                QMessageBox.warning(self, "Ошибка", f"Не удалось открыть файл: {str(e)}")

    def save_file(self):
        if self.current_file:
            try:
                with open(self.current_file, 'w', encoding='utf-8') as f:
                    f.write(self.textEdit.toPlainText())
                QMessageBox.information(self, "Успех", "Файл сохранен")
            except Exception as e:
                QMessageBox.warning(self, "Ошибка", f"Не удалось сохранить файл: {str(e)}")
        else:
            self.save_file_as()

    def save_file_as(self):
        filepath, _ = QFileDialog.getSaveFileName(self, "Сохранить файл")
        if filepath:
            try:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(self.textEdit.toPlainText())
                self.current_file = filepath
                self.setWindowTitle(f"Текстовый редактор - {filepath}")
                QMessageBox.information(self, "Успех", "Файл сохранен")
            except Exception as e:
                QMessageBox.warning(self, "Ошибка", f"Не удалось сохранить файл: {str(e)}")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = TextEditor()
    window.show()
    sys.exit(app.exec())