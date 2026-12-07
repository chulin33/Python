def stringToNum(s):
    return list(map(int,s.split(",")))


def n_w_h_input(name,weight,height):
    return (name.upper(),round(weight,1),round(height,1))


def n_w_h_output(name,weight,height):
    print(f"{name}'s weight is {weight} and his/her height is {height}")


def calcBMI(weight,height):
    BMI=weight/height/height*10000
    return round(BMI,1)


def bmiCat(bmi):
    if bmi<18.5:
        return "Underweight"
    elif bmi<25:
        return "Healthy"
    elif bmi<30:
        return "Overweight"
    elif bmi<40:
        return "Obese"
    else:
        return "Severely obese"


def bmiReport(name,weight,height,bmi,w_cat):
    return {name:{"weight":weight,"height":height,"BMI":bmi,"weight category":w_cat}}




def oddList(a,b):
    start=a if a%2!=0 else a+1
    return list(range(start,b+1,2))

def reverseString(s):
    return s[::-1]


def startAndEnd(rhyme):
    if rhyme[0]==rhyme[-1]:
        return True
    else:
        return False



def createBoard():
    return [["_","_","_"],["_","_","_"],["_","_","_"]]


def displayBoard(rhyme):
    for i in rhyme:
        print(i)


def getMove():
    a=int(input("Enter a number between 1 to 9:"))
    if 1<=a<=9:
        return a
    else:
        return False


def intToBoard(num):
    a,b=divmod(num-1,3)
    return (a,b)


def insertToBoard(t,board,bool_v):
    row=t[0]
    col=t[1]
    if board[row][col]=="_":
        if bool_v==True:
            board[row][col]="X"
            return (True,board)
        else:
            board[row][col]="O"
            return (True,board)
    else:
        return (False,board)


def checkDraw(board):
    for i in board:
        for j in i:
            if j=="_":
                return False
    return True


def checkWin(board):
    for i in range(3):
        if board[i][0]==board[i][1]==board[i][2]!="_":
            return True
        if board[0][i]==board[1][i]==board[2][i]!="_":
            return True
    if board[0][0]==board[1][1]==board[2][2]!="_":
        return True
    if board[0][2]==board[1][1]==board[2][0]!="_":
        return True
    return False




