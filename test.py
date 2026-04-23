from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QGridLayout, QStackedLayout, QWidget, QStackedWidget
from layout_colorwidget import Color
from Game import game

# Subclass QMainWindow to customize your application's main window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("OTRIO")
        button = QPushButton("Press Me!")

        self.setFixedSize(QSize(700, 700))

        layout = QGridLayout()
        stack = QStackedLayout()
        layout.addWidget(Color("white"), 0,0)
        layout.addWidget(Color("white"), 0,1)
        layout.addWidget(Color("white"), 0,2)
        layout.addWidget(Color("white"), 1,0)
        layout.addWidget(Color("white"), 1,1)
        layout.addWidget(Color("white"), 1,2)
        layout.addWidget(Color("white"), 2,0)
        layout.addWidget(Color("white"), 2,1)
        layout.addWidget(Color("white"), 2,2)
        layout.addChildLayout(stack)
        stack.addChildWidget(Color("blue"))


        grid = QWidget()
        grid.setLayout(layout)
        self.setCentralWidget(grid)


winGame = QApplication([])

window = MainWindow()
window.show()

winGame.exec()