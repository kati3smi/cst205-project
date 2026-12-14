'''
you will never guess who made this broooo
(kt)
'''

import sys

from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QFileDialog,
    QHBoxLayout, QPushButton, QLabel, QScrollArea,
    QLineEdit, QSpinBox, QColorDialog, QComboBox
)
from PySide6.QtGui import QColor
from PySide6.QtCore import Qt
from PIL import Image

from layer_widget import LayerWidget
from blend_functions import blend_stack
from text_features import save_text_image, clear_text_folder


class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.base_image = Image.new(
            'RGBA',
            (400, 400),
            color=(128, 128, 128, 255)
        )

        self.hbox = QHBoxLayout(self)
        self.vbox = QVBoxLayout()

        self.canvas = QLabel()
        self.canvas.setPixmap(self.base_image.toqpixmap())

        self.text_color = QColor("white")

        self.save_button = QPushButton('Save Image')
        self.save_button.clicked.connect(self.save_image)
        self.vbox.addWidget(self.save_button)

        self.add_button = QPushButton('Add Layer')
        self.add_button.clicked.connect(self.add_layer)
        self.vbox.addWidget(self.add_button)

        self.text_input = QLineEdit()
        self.text_input.setPlaceholderText("Enter text")
        self.vbox.addWidget(self.text_input)

        self.font_box = QComboBox()
        self.font_box.addItems([
            "Arial",
            "Helvetica",
            "Times",
            "Courier"
        ])
        self.vbox.addWidget(self.font_box)

        self.font_size = QSpinBox()
        self.font_size.setRange(8, 150)
        self.font_size.setValue(40)
        self.vbox.addWidget(self.font_size)

        self.text_color_button = QPushButton("Text Color")
        self.text_color_button.clicked.connect(self.choose_text_color)
        self.vbox.addWidget(self.text_color_button)

        self.add_text_button = QPushButton("Add Text")
        self.add_text_button.clicked.connect(self.add_text)
        self.vbox.addWidget(self.add_text_button)

        # widget that will contain the labels
        self.label_container = QWidget()
        self.label_layout = QVBoxLayout(self.label_container)
        self.label_layout.addStretch()

        # scroll area containing label_container
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setWidget(self.label_container)

        self.scroll_area.setFixedWidth(300)
        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarAlwaysOff
        )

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

        self.add_layer_from_path(image_path)

    def add_layer_from_path(self, image_path):
        self.count += 1

        new_layer = LayerWidget(image_path)

        new_layer.settingsChanged.connect(
            self.update_canvas
        )

        new_layer.deleteRequested.connect(
            self.remove_layer
        )
        
        self.label_layout.insertWidget(
            0,
            new_layer
        )

        self.update_canvas()

    def get_font_path(self):
        fonts = {
            "Arial":
                "/System/Library/Fonts/Supplemental/Arial.ttf",

            "Helvetica":
                "/System/Library/Fonts/Helvetica.ttc",

            "Times":
                "/System/Library/Fonts/Times.ttc",

            "Courier":
                "/System/Library/Fonts/Courier.ttc"
        }

        return fonts[
            self.font_box.currentText()
        ]

    def choose_text_color(self):
        color = QColorDialog.getColor(
            self.text_color,
            self
        )

        if color.isValid():
            self.text_color = color

    def add_text(self):
        text = self.text_input.text()

        if not text:
            return

        color = (
            self.text_color.red(),
            self.text_color.green(),
            self.text_color.blue(),
            255
        )

        file_path = save_text_image(
            text=text,
            font_path=self.get_font_path(),
            font_size=self.font_size.value(),
            color=color,
            size=self.base_image.size
        )

        self.add_layer_from_path(
            file_path
        )

        self.text_input.clear()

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
                widget.rgb_values,
                widget.rgb_change
            )
            for widget in reversed(widgets)
        ]

        image = blend_stack(
            self.base_image,
            layers,
            self.base_image.size
        )

        self.canvas.setPixmap(
            image.toqpixmap()
        )

    #delete text files when closing
    def closeEvent(self, event):
        clear_text_folder()
        event.accept()


app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())