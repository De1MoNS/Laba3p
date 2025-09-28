import sys
import os
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtMultimedia import QSoundEffect
from PyQt6.QtCore import QUrl
from PyQt6.uic import loadUi

# 7 Задание
class Piano(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi("Piano.ui", self)

        self.sounds = {}
        self.load_sounds()

        self.cButton.clicked.connect(lambda: self.play_note('C'))
        self.dButton.clicked.connect(lambda: self.play_note('D'))
        self.eButton.clicked.connect(lambda: self.play_note('E'))
        self.fButton.clicked.connect(lambda: self.play_note('F'))
        self.gButton.clicked.connect(lambda: self.play_note('G'))
        self.aButton.clicked.connect(lambda: self.play_note('A'))
        self.bButton.clicked.connect(lambda: self.play_note('B'))

    def load_sounds(self):
        notes = {
            'C': 'the-sound-of-the-note-do.wav',
            'D': 're-note-sound.wav',
            'E': 'the-sound-of-the-note-mi.wav',
            'F': 'fa-note-sound.wav',
            'G': 'salt-note-sound.wav',
            'A': 'the-sound-of-the-note-la.wav',
            'B': 'c-note-sound.wav'
        }

        for note, filename in notes.items():
            sound = QSoundEffect()
            file_path = os.path.join('sounds', filename)
            if os.path.exists(file_path):
                sound.setSource(QUrl.fromLocalFile(file_path))
                self.sounds[note] = sound

    def play_note(self, note):
        if note in self.sounds:
            self.sounds[note].play()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Piano()
    window.show()
    sys.exit(app.exec())