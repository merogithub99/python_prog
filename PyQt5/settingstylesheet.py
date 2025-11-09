import sys
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QLineEdit,
    QPushButton,
    QWidget,
    QHBoxLayout,
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon


# Mainwindow class inherits QMainWindow
class MainWindow(QMainWindow):
    def __init__(self):
        # this line calls the parent class QMainwindow cons
        super().__init__()

        # dont need setting geometry because we are using hboxlayout
        # self.setGeometry(700, 300, 500, 500)

        self.button1 = QPushButton("#1")
        self.button2 = QPushButton("#2")
        self.button3 = QPushButton("#3")
        self.setWindowIcon(QIcon("icon.jpg"))

        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        hbox = QHBoxLayout()

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)

        central_widget.setLayout(hbox)

        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")

        self.setStyleSheet(
            """ 
                  QPushButton{
                           font-size: 60px;
                           padding:15px 75px;
                           margin:25px;
                           border:3px solid;
                           border-radius:15px
                  }      


                  QPushButton#button1{
                  background-color:red;
                  }
                  QPushButton#button2{
                  background-color:green;
                  }
                  QPushButton#button3{
                  background-color:blue;
                  }
                  
                  QPushButton#button1:hover{
                  background-color:yellow;
                  }
                  QPushButton#button2:hover{
                  background-color:pink;
                  }
                  QPushButton#button3:hover{
                  background-color:brown;
                  }
                           """
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
