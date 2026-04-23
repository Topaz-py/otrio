class Square:
    def __init__(self, inner, middle, outer):
        self.inner = inner
        self.middle = middle
        self.outer = outer
    def __str__(self):
        return f"inner: {self.inner}\nmiddle: {self.middle}\nouter: {self.outer}\n"
    
def move(sq, level, setTo):
    if(available(sq, level)): 
        if (enoughPieces(setTo, level)):
            if (level == 1):
                setattr(sq, "inner", setTo)
            elif (level == 2):
                setattr(sq, "middle", setTo)
            elif (level == 3): 
                setattr(sq, "outer", setTo)
            else:
                print("error: level out of bounds")
        else:
            print("error: you don't have any more of that size")
    else:
        print("error: that spot is taken")

def available(sq, level):
    if (level == 1 and sq.inner == "null"):
        return True
    elif (level == 2 and sq.middle == "null"):
        return True
    elif (level == 3 and sq.outer == "null"):
        return True
    else:
        return False

def enoughPieces(color, level):
    count = 0
    for i in range(len(board)):
        for j in range(len(board[i])):
            if ((level == 1 and board[i][j].__getattribute__("inner") == color) or (level == 2 and board[i][j].__getattribute__("middle") == color) or (level == 3 and board[i][j].__getattribute__("outer") == color)):
                count += 1
    if (count >= 3):
        return False
    else:
        return True

def checkRow(row):
    if ((board[row][0].inner == board[row][1].inner == board[row][2].inner) and board[row][0].inner != "null"):
        return board[row][0].inner + " wins\n"
    elif ((board[row][0].middle == board[row][1].middle == board[row][2].middle) and board[row][0].middle != "null"):
        return board[row][0].middle + " wins\n"
    elif ((board[row][0].outer == board[row][1].outer == board[row][2].outer) and board[row][0].outer != "null"):
        return board[row][0].outer + " wins\n"
    elif (((board[row][0].outer == board[row][1].middle == board[row][2].inner) or (board[row][0].inner == board[row][1].middle == board[row][2].outer)) and board[row][1].middle != "null"):
        return board[row][1].middle + " wins\n"
    else:
        return "no winner"
def checkCol(col):
    if ((board[0][col].inner == board[1][col].inner == board[2][col].inner) and board[0][col].inner != "null"):
        return board[0][col].inner + " wins\n"
    elif ((board[0][col].middle == board[1][col].middle == board[2][col].middle) and board[0][col].middle != "null"):
        return board[0][col].middle + " wins\n"
    elif ((board[0][col].outer == board[1][col].outer == board[2][col].outer) and board[0][col].outer != "null"):
        return board[0][col].outer + " wins\n"
    elif (((board[0][col].outer == board[1][col].middle == board[2][col].inner) or (board[0][col].inner == board[1][col].middle == board[2][col].outer)) and board[1][col].middle != "null"):
        return board[1][col].middle + " wins\n"
    else:
        return "no winner"
def checkDiags():
    if(((board[0][0].inner == board[1][1].inner == board[2][2].inner) or (board[0][2].inner == board[1][1].inner == board[2][0].inner)) and board[1][1].inner != "null"):
        return board[1][1].inner + " wins\n"
    elif(((board[0][0].middle == board[1][1].middle == board[2][2].middle) or (board[0][2].middle == board[1][1].middle == board[2][0].middle)) and board[1][1].middle != "null"):
        return board[1][1].middle + " wins\n"
    elif(((board[0][0].outer == board[1][1].outer == board[2][2].outer) or (board[0][2].outer == board[1][1].outer == board[2][0].outer)) and board[1][1].outer != "null"):
        return board[1][1].outer + " wins\n"
    elif(((board[0][0].outer == board[1][1].middle == board[2][2].inner) or (board[0][2].outer == board[1][1].middle == board[2][0].inner)) and board[1][1].middle != "null"):
        return board[1][1].middle + " wins\n"
    elif(((board[0][0].inner == board[1][1].middle == board[2][2].outer) or (board[0][2].inner == board[1][1].middle == board[2][0].outer)) and board[1][1].middle != "null"):
        return board[1][1].middle + " wins\n"
    else:
        return "no winner"
def checkStack(sq):
    if((sq.inner == sq.middle == sq.outer) and sq.middle != "null"):
        return sq.middle + " wins\n"
    else:
        return "no winner"
def checkWinner():
    for i in range(0,3):
        if (checkRow(i) != "no winner"):
            return checkRow(i)
        elif (checkCol(i) != "no winner"):
            return checkCol(i)
    for i in range(len(board)):
        for j in range(len(board[i])):
            if (checkStack(board[i][j]) != "no winner"):
                return checkStack(board[i][j])
    if (checkDiags() != "no winner"):
        return checkDiags()
    return "no winner"

#i feel there's a more efficient way to do this, but i havent touched python in a hot second
square1 = Square("null","null","null")
square2 = Square("null","null","null")
square3 = Square("null","null","null")
square4 = Square("null","null","null")
square5 = Square("null","null","null")
square6 = Square("null","null","null")
square7 = Square("null","null","null")
square8 = Square("null","null","null")
square9 = Square("null","null","null")

board = [
    [square1, square2, square3],
    [square4, square5, square6],
    [square7, square8, square9]
]

def printBoard(): 
    for i in range(len(board)):
        for j in range(len(board[i])):
            print(board[i][j], end=" ")
        print()
