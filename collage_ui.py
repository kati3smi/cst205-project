import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QScrollArea, QLineEdit,
    QGraphicsView, QGraphicsScene, QGraphicsItem,
    QFontComboBox, QSpinBox, QColorDialog
)
from PySide6.QtGui import QPixmap, QFont, QColor
from PIL import Image


class Window(QWidget):
    def __init__(self):
        super().__init__()

        self.base_image = Image.new(
            "RGBA",
            (300, 400),
            color=(128, 128, 128, 255)
        )

        self.hbox = QHBoxLayout(self)
        self.vbox = QVBoxLayout()

        self.scene = QGraphicsScene()
        self.canvas = QGraphicsView(self.scene)

        self.image_item = self.scene.addPixmap(
            self.base_image.toqpixmap()
        )

        self.scene.setSceneRect(
            0,
            0,
            self.base_image.width,
            self.base_image.height
        )

        self.text_input = QLineEdit()
        self.text_input.setPlaceholderText("Enter text")
        self.vbox.addWidget(self.text_input)

        self.font_box = QFontComboBox()
        self.vbox.addWidget(self.font_box)

        self.font_size = QSpinBox()
        self.font_size.setRange(8, 150)
        self.font_size.setValue(30)
        self.vbox.addWidget(self.font_size)

        self.text_color = QColor("white")

        self.color_button = QPushButton("Choose Color")
        self.color_button.clicked.connect(self.choose_color)
        self.vbox.addWidget(self.color_button)

        self.text_button = QPushButton("Add Text")
        self.text_button.clicked.connect(self.add_text)
        self.vbox.addWidget(self.text_button)

        self.delete_button = QPushButton("Delete Selected Text")
        self.delete_button.clicked.connect(self.delete_text)
        self.vbox.addWidget(self.delete_button)

        self.add_button = QPushButton("Add widget")
        self.add_button.clicked.connect(self.add_widget)
        self.vbox.addWidget(self.add_button)

        self.label_container = QWidget()
        self.label_layout = QVBoxLayout(self.label_container)
        self.label_layout.addStretch()

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setWidget(self.label_container)

        self.vbox.addWidget(self.scroll_area)

        self.hbox.addWidget(self.canvas)
        self.hbox.addLayout(self.vbox)

        self.count = 0

    def add_text(self):
        text = self.text_input.text()

        if not text:
            return

        font = QFont(self.font_box.currentFont())
        font.setPointSize(self.font_size.value())

        text_item = self.scene.addText(text, font)
        text_item.setDefaultTextColor(self.text_color)

        text_item.setFlag(
            QGraphicsItem.GraphicsItemFlag.ItemIsMovable,
            True
        )

        text_item.setFlag(
            QGraphicsItem.GraphicsItemFlag.ItemIsSelectable,
            True
        )

        text_item.setPos(50, 50)

        self.count += 1

        new_widget = QLabel(f"Text {self.count}: {text}")
        self.label_layout.insertWidget(0, new_widget)

        self.text_input.clear()

    def choose_color(self):
        color = QColorDialog.getColor(self.text_color, self)

        if color.isValid():
            self.text_color = color

    def delete_text(self):
        selected_items = self.scene.selectedItems()

        for item in selected_items:
            if item != self.image_item:
                self.scene.removeItem(item)

    def add_widget(self):
        self.count += 1

        new_widget = QLabel(f"Layer {self.count}")

        self.label_layout.insertWidget(0, new_widget)


app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())