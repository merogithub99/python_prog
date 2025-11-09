import sys
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QLabel,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
)
from PyQt5.QtGui import QIcon


# Mainwindow class inherits QMainWindow
class MainWindow(QMainWindow):
    def __init__(self):
        # this line calls the parent class QMainwindow cons
        super().__init__()
        self.setWindowTitle("My first pyqt5 app")
        self.setGeometry(700, 300, 500, 500)
        self.setWindowIcon(QIcon("icon.jpg"))
        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        label1 = QLabel("no 1", self)
        label2 = QLabel("no 2", self)
        label3 = QLabel("no 3", self)
        label4 = QLabel("no 4", self)
        label5 = QLabel("no 5", self)

        label1.setStyleSheet("background-color:red;")
        label2.setStyleSheet("background-color:black;" "color:white;")
        label3.setStyleSheet("background-color:yellow;")
        label4.setStyleSheet("background-color:green;")
        label5.setStyleSheet("background-color:blue;" "color:white;")

        # vbox = QVBoxLayout()
        hbox = QHBoxLayout()
        grid =QGridLayout()

        # vbox.addWidget(label1)
        # vbox.addWidget(label2)
        # vbox.addWidget(label3)
        # vbox.addWidget(label4)
        # vbox.addWidget(label5)

        # hbox.addWidget(label1)
        # hbox.addWidget(label2)
        # hbox.addWidget(label3)
        # hbox.addWidget(label4)
        # hbox.addWidget(label5)

        # for grid layout
        grid.addWidget(label2,0,0)
        grid.addWidget(label3,0,1)
        grid.addWidget(label1,1,0)
        grid.addWidget(label4,1,1)
        grid.addWidget(label5,2,0)


        # central_widget.setLayout(vbox)
        # central_widget.setLayout(hbox)
        central_widget.setLayout(grid)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
