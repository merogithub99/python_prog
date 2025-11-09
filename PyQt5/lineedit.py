import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QPushButton
from PyQt5.QtCore import Qt 
from PyQt5.QtGui import QIcon


# Mainwindow class inherits QMainWindow
class MainWindow(QMainWindow):
    def __init__(self):
        # this line calls the parent class QMainwindow cons
        super().__init__()
        self.setWindowTitle("My first pyqt5 app")
        self.setGeometry(700, 300, 500, 500)
        self.setWindowIcon(QIcon("icon.jpg"))
        self.line_edit = QLineEdit(self)
        self.button = QPushButton("submit", self)

        self.initUI()

    def initUI(self):
        self.line_edit.setGeometry(10, 10, 200, 40)
        self.button.setGeometry(10, 60, 200, 40)

        self.line_edit.setStyleSheet("font-size:25px;" "font-family:Arial;")
        self.button.setStyleSheet("font-size:25px;" "font-family:Arial;")
        self.button.clicked.connect(self.submit)
        self.line_edit.setPlaceholderText("Enter your name")

    def submit(self):
        # print("test")
        text = self.line_edit.text()
        print(f"Hello {text}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
