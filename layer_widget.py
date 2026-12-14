'''
yoyoyo this one was made by kt YUH
'''

import sys
from pathlib import Path
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QSlider,
    QToolButton, QMenu, QWidgetAction, QPushButton, QComboBox
)
from PySide6.QtCore import Qt, Signal

blend_name = [
    'Normal',
    'Overlay',
    'Divide',
    'Grain Merge',
    'Grain Extract',
    'Subtract',
    'Difference',
    'Hard Light',
    'Multiply',
    'Darken Only',
    'Addition',
    'Dodge',
    'Lighten Only',
    'Soft Light'
]


class RGBPopup(QWidget):
    colorChanged = Signal()

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        self.colors = {}

        for name in ['R', 'G', 'B']:
            row = QHBoxLayout()

            label = QLabel(f'{name}:')
            value_label = QLabel('0')
            value_label.setFixedWidth(30)

            slider = QSlider(Qt.Horizontal)
            slider.setRange(-100, 100)
            slider.setValue(0)

            self.colors[name] = slider

            slider.valueChanged.connect(
                lambda value, output=value_label:
                output.setText(str(value))
            )

            slider.valueChanged.connect(
                lambda: self.colorChanged.emit()
            )

            row.addWidget(label)
            row.addWidget(slider)
            row.addWidget(value_label)

            layout.addLayout(row)

    def get_values(self):
        return {
            name: color.value()
            for name, color in self.colors.items()
        }


class LayerWidget(QWidget):
    deleteRequested = Signal(object)
    settingsChanged = Signal()

    def __init__(self, image_path):
        super().__init__()

        self.setFixedSize(280, 75)

        # create layouts
        v_layout = QVBoxLayout(self)
        h_layout = QHBoxLayout() # top
        o_layout = QHBoxLayout() # bottom

        v_layout.setContentsMargins(1, 1, 1, 1)
        v_layout.setSpacing(2)

        h_layout.setContentsMargins(0, 0, 0, 0)
        h_layout.setSpacing(2)

        o_layout.setContentsMargins(0, 0, 0, 0)
        o_layout.setSpacing(2)

        #create visibility button
        self.vis_button = QPushButton('V')
        self.vis_button.setCheckable(True)
        self.vis_button.setChecked(True)
        self.vis_button.setFixedSize(20, 20)

        # connect pushbutton to change layer visibility
        self.vis_button.toggled.connect(
            lambda: self.settingsChanged.emit()
        )

        # add visibility button to top layout
        h_layout.addWidget(self.vis_button)

        # create layer name
        self.image_path = image_path
        layer_name = QLabel(Path(self.image_path).name)
        layer_name.setMinimumWidth(0)

        #add layer name to top layout
        h_layout.addWidget(layer_name)

        # create blend dropdown
        self.blend = QComboBox()
        self.blend.addItems(blend_name)
        self.blend.setCurrentText('Normal')

        # connect blend to actually blend images
        self.blend.currentTextChanged.connect(
            lambda: self.settingsChanged.emit()
        )

        # add blend to top layout
        h_layout.addWidget(self.blend)

        # create rgb sliders
        rgb_button = QToolButton()
        rgb_button.setText('RGB')
        rgb_button.setPopupMode(QToolButton.InstantPopup)

        rgb_sliders = QMenu(rgb_button)

        self.rgb_values = {
            'R': 0,
            'G': 0,
            'B': 0
        }

        self.rgb_change = False

        self.rgb_popup = RGBPopup()

        action = QWidgetAction(rgb_sliders)
        action.setDefaultWidget(self.rgb_popup)
        rgb_sliders.addAction(action)
        rgb_button.setMenu(rgb_sliders)

        self.rgb_popup.colorChanged.connect(
            self.get_color
        )

        #add rgb sliders to top layout
        h_layout.addWidget(rgb_button)

        #create delete button
        delete_button = QPushButton('x')
        delete_button.setFixedSize(20, 20)
        
        delete_button.clicked.connect(
            lambda: self.deleteRequested.emit(self)
        )

        # add delete button to top layout
        h_layout.addWidget(delete_button)

        # create opacity slider
        o_label = QLabel('Opacity:')
        o_value = QLabel('100')
        o_value.setFixedWidth(30)

        self.opacity = QSlider(Qt.Horizontal)
        self.opacity.setRange(0, 100)
        self.opacity.setValue(100)

        # change to change opacity of image
        self.opacity.valueChanged.connect(
            lambda: self.settingsChanged.emit()
        )

        self.opacity.valueChanged.connect(
            lambda value, output=o_value:
            output.setText(str(value))
        )

        # add opacity slider to bottom layout
        o_layout.addWidget(o_label)
        o_layout.addWidget(self.opacity)
        o_layout.addWidget(o_value)

        # add layouts to self layout
        v_layout.addLayout(h_layout)
        v_layout.addLayout(o_layout)

    def get_color(self):
        self.rgb_values = self.rgb_popup.get_values()
        self.rgb_change = True
        self.settingsChanged.emit()



# app = QApplication(sys.argv)
# window = LayerWidget('temp name')
# window.show()
# sys.exit(app.exec())