'''
you will never guess who made this broooo
(kt)
'''

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QFileDialog,
    QHBoxLayout, QPushButton, QLabel, QScrollArea
)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt
from PIL import Image

from layer_widget import LayerWidget
from blend_functions import blend_stack


class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.base_image = Image.new('RGBA', (400, 400), color=(128, 128, 128, 255))

        self.hbox = QHBoxLayout(self)
        self.vbox = QVBoxLayout()

        self.canvas = QLabel()
        self.canvas.setPixmap(self.base_image.toqpixmap())

        self.save_button = QPushButton('Save Image')
        self.save_button.clicked.connect(self.save_image)
        self.vbox.addWidget(self.save_button)

        self.add_button = QPushButton('Add Layer')
        self.add_button.clicked.connect(self.add_layer)
        self.vbox.addWidget(self.add_button)

        # widget that will contain the labels
        self.label_container = QWidget()
        self.label_layout = QVBoxLayout(self.label_container)
        self.label_layout.addStretch()

        # scroll area containing label_container
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setWidget(self.label_container)

        self.scroll_area.setFixedWidth(300)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self.vbox.addWidget(self.scroll_area)

        self.hbox.addWidget(self.canvas)
        self.hbox.addLayout(self.vbox)

        self.count = 0

    def save_image(self):
        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Save Image",
            "",
            "PNG Image (*.png);;JPEG Image (*.jpg *.jpeg)"
        )
        if not filename:
            return
        
        pixmap = self.canvas.pixmap()
        check = pixmap.save(filename)
        if not check:
            print("failed")
        print("saveimagecalled")

    def add_layer(self):
        image_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select an image",
            "",
            "Images (*.jpg *.jpeg *.png)"
        )

        if not image_path:
            return

        self.count += 1
        new_layer = LayerWidget(image_path)
        new_layer.settingsChanged.connect(self.update_canvas)
        new_layer.deleteRequested.connect(self.remove_layer)
        
        self.label_layout.insertWidget(0, new_layer)
        self.update_canvas()

    def remove_layer(self, layer):
        self.label_layout.removeWidget(layer)
        layer.deleteLater()
        self.update_canvas()

    def update_canvas(self):
        widgets = [
            self.label_layout.itemAt(i).widget()
            for i in range(self.label_layout.count())
            if self.label_layout.itemAt(i).widget() is not None
        ]

        layers = [
            (
                widget.image_path,
                widget.blend.currentText(),
                widget.opacity.value(),
                widget.vis_button.isChecked(),
            )
            for widget in reversed(widgets)
        ]

        image = blend_stack(self.base_image, layers, self.base_image.size)
        self.canvas.setPixmap(image.toqpixmap())



app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())