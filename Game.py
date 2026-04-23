from Main import board, move, checkWinner, Square, printBoard, available, enoughPieces
from PyQt6.QtWidgets import QApplication, QWidget, QMainWindow, QPushButton
from PyQt6.QtCore import QSize, Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("OTRIO")
        button = QPushButton("Press Me!")

        # Set the central widget of the Window.
        self.setCentralWidget(button)


# game = QApplication([])

# window = QMainWindow()
# window.show()
# game.exec()

def inputToSquare(inp):
    if (inp == "square1"):
        return board[0][0]
    elif (inp == "square2"):
        return board[0][1]
    elif (inp == "square3"):
        return board[0][2]
    elif (inp == "square4"):
        return board[1][0]
    elif (inp == "square5"):
        return board[1][1]
    elif (inp == "square6"):
        return board[1][2]
    elif (inp == "square7"):
        return board[2][0]
    elif (inp == "square8"):
        return board[2][1]
    elif (inp == "square9"):
        return board[2][2]

def game():
    turn = 0
    while (checkWinner() != "no winner"):
        printBoard()
        turnOver = False
        if (turn%4 == 0):
            color = "RED"
        elif (turn%4 == 1):
            color = "YELLOW"
        elif (turn%4 == 2):
            color = "GREEN"
        elif (turn%4 == 3):
            color = "BLUE"
        print(color + "'s turn\n")
        while (turnOver == False):
            square = input("what square would you like to play in: ")
            level = input("what level: ")
            if (available(inputToSquare(square), int(level)), enoughPieces(color, int(level))):
                move(inputToSquare(square), int(level), color)
                turnOver = True
            else:
                print("error. please input a valid square/level")
        turn += 1
    print (checkWinner())

game()
# window = QWidget()
# window.show()
# game.exec()