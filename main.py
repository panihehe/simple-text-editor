from PyQt6.QtCore import *
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QTextEdit, QVBoxLayout, QHBoxLayout, QWidget, QFileDialog, QSizePolicy
from PyQt6 import QtGui, QtQuick
import os

# Only needed for access to command line arguments
import sys

winWidth = 1280
winHeight = 720
pageWidth = int(winWidth / 2.3)
pageHeight = winHeight

class LeftContainer(QWidget):
    def __init__(self):
        super().__init__()

    # Left Container
        self.leftContainer = QWidget()
        leftContainer = self.leftContainer
        leftContainer.setMaximumSize(QSize(80, pageHeight))
        leftContainer.setStyleSheet("""
            QWidget {
            background-color: #000000;
            border-radius: 5px;
            padding: 0px;
            }
        """)

        leftLayout = QVBoxLayout()
        leftLayout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.leftContainer.setLayout(leftLayout)

        # Left-Top Container
        self.leftTopC = QWidget()
        leftTopC = self.leftTopC
        leftTopC.setMaximumHeight(100)
        leftTopC.setStyleSheet("""
            QWidget {
            background-color: #000000;
            border: 2px solid #ffffff;
            border-radius: 5px;
            padding: 0px;
            }
        """)

        leftTopLayout = QVBoxLayout()
        leftTopLayout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        leftTopC.setLayout(leftTopLayout)

        self.openFileButton = QPushButton()
        openFileButton = self.openFileButton
        openFileButton.setFixedSize(QSize(30, 30))
        openFileButton.setIcon(QtGui.QIcon('files_icon.jpg'))
        openFileButton.setIconSize(QSize(30,30))
        openFileButton.setCursor(Qt.CursorShape.PointingHandCursor)

        self.saveFileButton = QPushButton()
        saveFileButton = self.saveFileButton
        saveFileButton.setFixedSize(QSize(30, 30))
        saveFileButton.setIcon(QtGui.QIcon('save_icon.jpg'))
        saveFileButton.setIconSize(QSize(30, 30))
        saveFileButton.setCursor(Qt.CursorShape.PointingHandCursor)

        leftTopLayout.addWidget(self.saveFileButton)
        leftTopLayout.addWidget(self.openFileButton)

        # Left-Bottom Container
        self.leftBottomC = QWidget()
        leftBottomC = self.leftBottomC
        leftBottomLayout = QVBoxLayout()
        leftBottomLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        leftBottomC.setLayout(leftBottomLayout)
        leftBottomC.setStyleSheet("""
            QWidget {
            background-color: #000000;
            border: 2px solid #ffffff;
            border-radius: 5px;
            padding: 0px;
            }
        """)

        self.increaseFontSize = QPushButton()
        increaseFontSize = self.increaseFontSize
        increaseFontSize.setFixedSize(QSize(30, 30))
        increaseFontSize.setCursor(Qt.CursorShape.PointingHandCursor)
        increaseFontSize.setStyleSheet("""
            QPushButton {
            background-color: #ffffff;
            border: 2px solid #4a90e2;
            border-radius: 5px;
            padding: 8px;}
        """)
        increaseFontSize.setIcon(QtGui.QIcon('arrowUp.png'))
        increaseFontSize.setIconSize(QSize(30, 30))

        self.decreaseFontSize = QPushButton()
        decreaseFontSize = self.decreaseFontSize
        decreaseFontSize.setFixedSize(QSize(30, 30))
        decreaseFontSize.setCursor(Qt.CursorShape.PointingHandCursor)
        decreaseFontSize.setStyleSheet("""
            QPushButton {
            background-color: #ffffff;
            border: 2px solid #4a90e2;
            border-radius: 5px;
            padding: 8px;}
        """)
        decreaseFontSize.setIcon(QtGui.QIcon('arrowDown.png'))
        decreaseFontSize.setIconSize(QSize(30, 30))

        leftBottomLayout.addWidget(increaseFontSize)
        leftBottomLayout.addWidget(decreaseFontSize)
        
        # TODO: Widgets for left bottom container (add to bottom layout)

        # Left-Widgets
        leftLayout.addWidget(leftTopC)
        leftLayout.addWidget(leftBottomC)
      
class MiddleContainer(QWidget):
    def __init__(self):
        super().__init__()

        # Middle Container
        self.middleContainer = QWidget()
        middleContainer = self.middleContainer
        middleContainer.setMaximumSize(QSize(pageWidth, pageHeight))
        middleContainer.setStyleSheet(
            """
            QWidget {
                background-color: #000000;
                border-radius: 5px;
                padding: 0px;
            }"""
            )

        middleLayout = QVBoxLayout()
        middleContainer.setLayout(middleLayout)

        self.textInputField = QTextEdit()
        textInputField = self.textInputField
        textInputField.setLineWrapMode(QTextEdit.LineWrapMode.WidgetWidth)
        textInputField.setMaximumWidth(pageWidth)
        textInputField.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Expanding)
        textInputField.setStyleSheet("""
            QTextEdit {
            background-color: #000000;
            color: #ffffff;
            border: 2px solid #4a90e2;
            border-radius: 5px;
            padding: 8px;
            font-family: "Segoe UI", Arial;
            }
        """)
        textInputField.setFontPointSize(14.0)
        textInputField.setCursorWidth(2)
        textInputField.ensureCursorVisible()

        middleLayout.addWidget(textInputField)

class RightContainer(QWidget):
    def __init__(self):
        super().__init__()

    # Right Container
        self.rightContainer = QWidget()
        rightContainer = self.rightContainer
        rightContainer.setStyleSheet(
            """
            QWidget {
                background-color: #000000;
                border-radius: 5px;
                padding: 0px;
            }"""
            )

        rightLayout = QVBoxLayout()
        rightLayout.setAlignment(Qt.AlignmentFlag.AlignTop)
        rightContainer.setLayout(rightLayout)

        # Right-Top Container
        self.rightTopC = QWidget()
        rightTopC = self.rightTopC
        rightTopC.setMaximumHeight(100)
        rightTopC.setMaximumWidth(winWidth - 80 - pageWidth)
        rightTopC.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Expanding)

        rightTopLayout = QVBoxLayout()
        rightTopLayout.setAlignment(Qt.AlignmentFlag.AlignTop)
        rightTopC.setLayout(rightTopLayout)

        self.chat = QLabel()
        chat = self.chat
        chat.setStyleSheet("""
            QLabel {
            background-color: #000000;
            color: #ffffff;
            border: 2px solid #4a90e2;
            border-radius: 5px;
            padding: 8px;
            font-family: "Segoe UI", Arial;
            font-size: 14px;}
        """)
        chat.setMaximumWidth(winWidth-695)
        chat.setWordWrap(True)
        chat.setAlignment(Qt.AlignmentFlag.AlignTop)

        rightTopLayout.addWidget(chat)

        # Right-Bottom Container
        self.rightBottomC = QWidget()
        rightBottomC = self.rightBottomC

        rightBottomLayout = QVBoxLayout()
        rightBottomLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        rightBottomC.setLayout(rightBottomLayout)

        # TODO: Widgets for right bottom container (add to bottom layout)

        # Right-Widgets
        rightLayout.addWidget(self.rightTopC)
        rightLayout.addWidget(self.rightBottomC)

# Subclass QMainWindow to customize your application's main window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        #self.showFullScreen() TODO Have to work on that

        self.setWindowTitle("TextEditor")
        self.setFixedSize(QSize(winWidth, winHeight))
        self.setWindowIcon(QtGui.QIcon('write.png'))

        self.leftPart = LeftContainer()
        self.leftPart.openFileButton.clicked.connect(self.openFileButton_was_clicked)
        self.leftPart.saveFileButton.clicked.connect(self.saveButton_was_clicked)

        self.middlePart = MiddleContainer()

        self.rightPart = RightContainer()

        self.leftPart.increaseFontSize.clicked.connect(lambda: self.resizeFontBy(1))
        self.leftPart.decreaseFontSize.clicked.connect(lambda: self.resizeFontBy(-1))

        # Main Container
        self.mainContainer = QWidget()
        mainLayout = QHBoxLayout()
        self.mainContainer.setLayout(mainLayout)

        mainLayout.addWidget(self.leftPart.leftContainer)
        mainLayout.addWidget(self.middlePart.middleContainer)
        mainLayout.addWidget(self.rightPart.rightContainer)

        self.setCentralWidget(self.mainContainer) 

    def saveButton_was_clicked(self):

        openedFileField = self.middlePart.textInputField
        chat = self.rightPart.chat

        # If file opened
        if openedFileField.documentTitle():
            with open(openedFileField.documentTitle(), "w", encoding="utf-8") as file:
                file.write(openedFileField.toPlainText())
            chat.setText("Changes saved")
            file.close()
        # If new file should be created
        elif openedFileField.toPlainText():
            new_file_addr = os.path.abspath(os.getcwd()) + "/TXTFiles/new_file"
            try:
                file = open(new_file_addr + ".txt", "x", encoding="utf-8")
                new_file_addr += ".txt"
            except:
                    i = 1
                    go_on_sig = True
                    while go_on_sig:
                        try:
                            file = open(new_file_addr + "(" + str(i) + ").txt", "x", encoding="utf-8")
                            new_file_addr = new_file_addr + "(" + str(i) + ").txt"
                            go_on_sig = False
                        except:
                            i += 1
            file = open(new_file_addr, "w", encoding="utf-8")
            file.write(openedFileField.toPlainText())
            chat.setText("Changes saved to a new file under the following address: \n" + new_file_addr)
            openedFileField.setDocumentTitle(new_file_addr)
            file.close()
        else:
            chat.setText("Can't save blank file")


    def openFileButton_was_clicked(self):

        chat = self.rightPart.chat

        txtFileInfo = QFileDialog.getOpenFileName(
            self,
            "Open File",
            "Choose a txt-file",
            "TXT Files (*.txt)",
        )
        txtpath = txtFileInfo[0]
        
        if txtpath != '':
            chat.setText("Opened the file under the following address: \n" + txtpath)
            self.showTheChosenFile(txtpath)
        else:
            chat.setText("Haven't chosen any valid file.")
            return 
    
    def showTheChosenFile(self, txtpath):

        openedFileField = self.middlePart.textInputField

        with open(txtpath, "r", encoding="utf-8") as file:
            inhalt = file.read()
       
        openedFileField.setText(inhalt)
        openedFileField.setDocumentTitle(txtpath)
        file.close()

    def resizeFontBy(self, offset):
        textInput = self.middlePart.textInputField
        oldFontSize = textInput.fontPointSize()
        textInput.setFontPointSize(oldFontSize + offset)
        
        chat = self.rightPart.chat
        chat.setText("Changed font size from " + str(oldFontSize) + " to " + str(oldFontSize + offset))



app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()
