import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QLabel, QScrollArea
)
from PySide6.QtGui import QPixmap
from PIL import Image


class Window(QWidget):
    def __init__(self):
        super().__init__()

        base_image = Image.new('RGBA', (300, 400), color=(128, 128, 128, 255))

        self.hbox = QHBoxLayout(self)
        self.vbox = QVBoxLayout()

        self.canvas = QLabel()
        self.canvas.setPixmap(base_image.toqpixmap())

        self.add_button = QPushButton('Add widget')
        self.add_button.clicked.connect(self.add_widget)
        self.vbox.addWidget(self.add_button)

        # Widget that will contain the labels
        self.label_container = QWidget()
        self.label_layout = QVBoxLayout(self.label_container)
        self.label_layout.addStretch()

        # Scroll area containing label_container
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setWidget(self.label_container)

        self.vbox.addWidget(self.scroll_area)

        self.hbox.addWidget(self.canvas)
        self.hbox.addLayout(self.vbox)

        self.count = 0

    def add_widget(self):
        self.count += 1

        new_widget = QLabel(f'Layer {self.count}')

        self.label_layout.insertWidget(0, new_widget)



app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())