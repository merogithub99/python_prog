import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QPixmap


# Mainwindow class inherits QMainWindow
class MainWindow(QMainWindow):
    def __init__(self):
        # this line calls the parent class QMainwindow cons
        super().__init__()
        self.setWindowTitle("My first pyqt5 app")
        self.setGeometry(700, 300, 500, 500)
        self.setWindowIcon(QIcon("icon.jpg"))
        # self refers to the window object
        label = QLabel(self)
        label.setGeometry(0, 0, 250, 250)

        pixmap = QPixmap("icon.jpg")
        label.setPixmap(pixmap)
        label.setScaledContents(True)

        label.setGeometry(
            self.width() - label.width(), self.height() - label.height(), 250, 250
        )
        # for center
        label.setGeometry(
            (self.width() - label.width()) // 2,
            (self.height() - label.height()) // 2,
            250,
            250,
        )


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
