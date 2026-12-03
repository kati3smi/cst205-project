import sys
from PySide6.QtWidgets import (QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QComboBox,QHBoxLayout)
from PySide6.QtCore import Slot
from PySide6.QtCore import Qt
from functools import partial
import tkinter as tk
from tkinter import filedialog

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
        
        self.color = Qt.white
        hbox = QHBoxLayout()
        vboxL = QVBoxLayout()
        vboxR = QVBoxLayout()
        hbox.addLayout(vboxL)
        hbox.addLayout(vboxR)


        #Image Display
        imageLabel = QLabel(self)
        vboxL.addWidget(imageLabel)
    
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

            

        
    def upload1(self):
        #open window to select an image file and then saves the path
        root = tk.Tk()
        root.withdraw()
        # Bring the dialog to the front
        root.attributes("-topmost", True)

        file_path = filedialog.askopenfilename(
            title="Select a file",
            filetypes=[("JPG files", "*.jpg"), ("PNG files", "*.png"), ("IMG files", "*.img")]
        )

        self.imagePath1 = file_path
        self.imagePathLabel1.setText(file_path)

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
