def allCoords():
    board=[(r,c) for r in range(3) for c in range(3)]
    return board

def allCoords():
    return [(r,c) for r in range(3) for c in range(3)]


def coordToInt(t):
    r=t[0]
    c=t[1]
    num=r*3+c+1
    return num

def coordToInt(t):
    return t[0]*3+t[1]+1

    
def intToCoords(n):
    r,c=divmod(n-1,3)
    return (r,c)

def intToCoords(n):
    return divmod(n-1,3)


def getSquare(board,n):
    r,c=divmod(n-1,3)
    return board[r][c]

def getSquare(board,n):
    r,c=divmod(n-1,3)
    return board[r][c]


def isValidCoord(t):
    r,c=t
    if 0<=r<=2 and 0<=c<=2:
        return True
    return False

def isValidCoord(t):
    return 0<=t[0]<=2 and 0<=t[1]<=2


def sameDiagonal(n1,n2):
    if (n1 in (1,5,9)) and (n2 in (1,5,9)):
        return True
    elif (n1 in (3,5,7)) and (n2 in (3,5,7)):
        return True
    return False

def sameDiagonal(n1,n2):
    return (n1 in (1,5,9) and n2 in (1,5,9)) or (n1 in (3,5,7) and n2 in (3,5,7))


def csvToFloats(s):
    return list(map(float,s.split(",")))

def csvToFloats(s):
    return list(map(float,s.split(",")))


def everyOther(l):
    return l[::2]

def everyOther(l):
    return l[::2]


def removeDuplicates(l):
    rhyme=[]
    for i in l:
        if i not in rhyme:
            rhyme.append(i)
    return rhyme

def removeDuplicates(l):
    return list(dict.fromkeys(l))


def wordFreq(s):
    content=list(s.split())
    book={k:content.count(k) for k in content}
    return book

from collections import Counter

def wordFreq(s):
    return dict(Counter(s.split()))


def countSymbol(board,symbol):
    rhyme=[]
    for i in range(3):
        times=board[i].count(symbol)
        rhyme.append(times)
    return sum(rhyme)

def countSymbol(board,symbol):
    return sum(row.count(symbol) for row in board)


def winnerSymbol(board):
    for i in range(3):
        if board[0][i]==board[1][i]==board[2][i]!="_":
            return board[0][i]
        if board[i][0]==board[i][1]==board[i][2]!="_":
            return board[i][0]
        if board[0][0]==board[1][1]==board[2][2]!="_":
            return board[0][0]
        if board[0][2]==board[1][1]==board[2][0]!="_":
            return board[0][2]
    return False

def winnerSymbol(board):
    lines = board + [[board[r][c] for r in range(3)] for c in range(3)]
    lines += [[board[0][0],board[1][1],board[2][2]],
              [board[0][2],board[1][1],board[2][0]]]
    for line in lines:
        if line[0]==line[1]==line[2]!="_":
            return line[0]
    return False

    
    
