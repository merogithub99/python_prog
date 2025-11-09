import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt


# Mainwindow class inherits QMainWindow
class MainWindow(QMainWindow):
    def __init__(self):
        # this line calls the parent class QMainwindow cons
        super().__init__()
        self.setWindowTitle("My first pyqt5 app")
        self.setGeometry(700, 300, 500, 500)
        self.setWindowIcon(QIcon("icon.jpg"))
        label = QLabel("Hello", self)
        label.setFont(QFont("Arial", 40))
        label.setGeometry(0, 0, 500, 100)
        label.setStyleSheet(
            "color:#32a873;"
            "background-color:#328ca8;"
            "font-weight:bold;"
            "font-style:italic;"
            "text-decoration:underline;"
        )
        # label.setAlignment(Qt.AlignTop) #vertically top
        # label.setAlignment(Qt.AlignBottom)
        # label.setAlignment(Qt.AlignVCenter)

        # label.setAlignment(Qt.AlignRight) #horizontally a right
        # label.setAlignment(Qt.AlignHCenter)
        # label.setAlignment(Qt.AlignHLeft)

        # label.setAlignment(Qt.AlignCenter | Qt.AlignTop)
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)  # cemter and bottom
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter)
        label.setAlignment(Qt.AlignCenter)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
