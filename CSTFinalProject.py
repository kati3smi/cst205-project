'''
deprecated ui file kept for demonstrative purposes, ignore unless shown by team (please)



import sys
from PySide6.QtWidgets import (QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QComboBox,QHBoxLayout, QSlider, QFileDialog, QGraphicsOpacityEffect)
from PySide6.QtCore import Slot
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from functools import partial
from PIL import Image
from PIL.ImageQt import ImageQt
#import tkinter as tk
#from tkinter import filedialog

from color_functions import (decrease_red, decrease_green, decrease_blue, increase_red, increase_green, increase_blue)

#creates a dictionary to be used by color selector
Modes = {
'Mode1': 0,
'Mode2': 1,
'Mode3': 2,
'Mode4': 3,
}











class ImageEditor(QWidget):
    def __init__(self):
        super().__init__()
        self.buttons = []
        self.layers = []
        self.imagePath1 = "none"
        self.mode = 0
        self.image = None # For color manip functions
        self.originalImage = None
        
        self.color = Qt.white
        hbox = QHBoxLayout()
        vboxL = QVBoxLayout()
        vboxR = QVBoxLayout()
        hbox.addLayout(vboxL)
        hbox.addLayout(vboxR)


        #Image Display
        self.imageLabel = QLabel(self)
        vboxL.addWidget(self.imageLabel)

        self.opacityEffect = QGraphicsOpacityEffect()
        self.opacityEffect.setOpacity(1.0)
        self.imageLabel.setGraphicsEffect(self.opacityEffect)
    
        vboxRT = QVBoxLayout()
        self.vboxRB = QVBoxLayout()
        vboxR.addLayout(vboxRT)
        vboxR.addLayout(self.vboxRB)


        #Image 1 Upload
        #Button opens window that allows selecting an image file and gets path
        imageUpload1 = QPushButton('Upload Image 1')
        imageUpload1.clicked.connect(self.upload1)
        vboxRT.addWidget(imageUpload1)
        self.imagePathLabel1 = QLabel("No Image Selected")
        vboxRT.addWidget(self.imagePathLabel1)

        # Opacity Slider
        self.opacityLabel = QLabel("Opacity: 100%")
        vboxRT.addWidget(self.opacityLabel)

        self.opacitySlider = QSlider(Qt.Horizontal)
        self.opacitySlider.setRange(0, 100)
        self.opacitySlider.setValue(100)
        self.opacitySlider.valueChanged.connect(self.changeOpacity)

        vboxRT.addWidget(self.opacitySlider)
        
        ####### Color Sliders ##########
        
        ### Red! ###
        self.redLabel = QLabel("Red: 100%")
        vboxRT.addWidget(self.redLabel)

        self.redSlider = QSlider(Qt.Horizontal)
        self.redSlider.setRange(-100, 100)
        self.redSlider.setValue(0)
        self.redSlider.valueChanged.connect(self.changeRed)
        vboxRT.addWidget(self.redSlider)

        ### Green! ###
        self.greenLabel = QLabel("Green: 100%")
        vboxRT.addWidget(self.greenLabel)

        self.greenSlider = QSlider(Qt.Horizontal)
        self.greenSlider.setRange(-100, 100)
        self.greenSlider.setValue(0)
        self.greenSlider.valueChanged.connect(self.changeGreen)
        vboxRT.addWidget(self.greenSlider)

        ### The third one! ###
        self.blueLabel = QLabel("Blue: 100%")
        vboxRT.addWidget(self.blueLabel)

        self.blueSlider = QSlider(Qt.Horizontal)
        self.blueSlider.setRange(-100, 100)
        self.blueSlider.setValue(0)
        self.blueSlider.valueChanged.connect(self.changeBlue)
        vboxRT.addWidget(self.blueSlider)
    

        #Mode Selector
        self.combo = QComboBox()
        self.combo.addItems(list(Modes.keys()))
        self.combo.currentIndex = 0
        self.combo.currentTextChanged.connect(self.on_select)
        vboxRT.addWidget(self.combo)
        nextButton = QPushButton("Submit")
        nextButton.clicked.connect(self.nextWindow)
        vboxRT.addWidget(nextButton)
    
        
    

        self.setLayout(hbox)
        self.resize(400, 400)
        self.show()

    def changeOpacity(self, value):
        self.opacityEffect.setOpacity(value / 100)
        self.opacityLabel.setText(f"Opacity: {value}%")

    def changeRed(self, value):
        if (self.image == None):
            print("ERROR: No image initialized")
            return
        self.image = self.originalImage.copy()
        change_val = abs(value) * 0.01
        if (value < 0):
            self.image = decrease_red(self.image, change_val)
        elif (value > 0):
            self.image = increase_red(self.image, change_val)
        qimage = ImageQt(self.image) # Update displayed image
        pixmap = QPixmap.fromImage(qimage)
        self.imageLabel.setPixmap(
            pixmap.scaled(300, 400, Qt.KeepAspectRatio)
        )
        self.redLabel.setText(f"Red: {value}%")

    def changeGreen(self, value):
        if (self.image == None):
            print("ERROR: No image initialized")
            return
        self.image = self.originalImage.copy()
        change_val = abs(value) * 0.01
        if (value < 0):
            self.image = decrease_green(self.image, change_val)
        elif (value > 0):
            self.image = increase_green(self.image, change_val)
        qimage = ImageQt(self.image) # Update displayed image
        pixmap = QPixmap.fromImage(qimage)
        self.imageLabel.setPixmap(
            pixmap.scaled(300, 400, Qt.KeepAspectRatio)
        )
        self.greenLabel.setText(f"Green: {value}%")

    def changeBlue(self, value):
        if (self.image == None):
            print("ERROR: No image initialized")
            return
        self.image = self.originalImage.copy()
        change_val = abs(value) * 0.01
        if (value < 0):
            self.image = decrease_blue(self.image, change_val)
        elif (value > 0):
            self.image = increase_blue(self.image, change_val)
        qimage = ImageQt(self.image) # Update displayed image
        pixmap = QPixmap.fromImage(qimage)
        self.imageLabel.setPixmap(
            pixmap.scaled(300, 400, Qt.KeepAspectRatio)
        )
        self.blueLabel.setText(f"Blue: {value}%")


    def upload1(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select an Image",
            "",
            "Image Files (*.jpg *.jpeg *.png)"
        )

        if file_path:
            self.imagePath1 = file_path
            self.imagePathLabel1.setText(file_path)
            self.originalImage = Image.open(file_path).copy()
            self.image = self.originalImage.copy()

            pixmap = QPixmap(file_path)
            self.imageLabel.setPixmap(
                pixmap.scaled(300, 400, Qt.KeepAspectRatio)
            )    

    def delLayer(self, button, index):
        self.vboxRB.removeWidget(button)
        button.deleteLater()
        self.layers.pop(index)
        self.buttons.pop(index)
    

    
    def nextWindow(self):
        #will use mode selected in comboBox and open up new window with relevant entry fields
        button = QPushButton(f'Delete Layer {len(self.layers) + 1}')
        button.clicked.connect(partial(self.delLayer, button, len(self.layers)))
        self.buttons.append(button)
        layerData = []
        self.layers.append(layerData)
        self.vboxRB.addWidget(button)
        

    @Slot(str) # this signal passes a string
    def on_select(self, name):
        #changes attribute to selected color
        self.mode = Modes[name]
    






class ImageEditor2(QWidget):

    def __init__(self, Mode):
        super().__init__()
        #window looks different depending on Mode passed in
    
        




my_app = QApplication([])
my_win = ImageEditor()
sys.exit(my_app.exec())

'''