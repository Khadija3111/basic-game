board = {1: " ", 2: " ", 3: " ",
         4: " ", 5: " ", 6: " ",
         7: " ", 8: " ", 9: " "}

player = "K"
computer = "O"

def printBoard(board):
    print(board[1] + "|" + board[2] + "|" + board[3])
    print("------")
    print(board[4] + "|" + board[5] + "|" + board[6])
    print("------")
    print(board[7] + "|" + board[8] + "|" + board[9])
    print("\n")

def spaceIsFree(position):
    return board[position] == " "

def insertLetter(letter, position):
    if spaceIsFree(position):
        board[position] = letter
        printBoard(board)
        if checkWin():
            print("Player wins!" if letter == player else "Bot wins!")
            exit()
        elif checkDraw():
            print("Draw")
            exit()
    else:
        print("Invalid position")
        position = int(input("Please enter a new position: "))
        insertLetter(letter, position)

def checkWin():
    return (board[1] == board[2] == board[3] != " ") or \
           (board[4] == board[5] == board[6] != " ") or \
           (board[7] == board[8] == board[9] != " ") or \
           (board[1] == board[4] == board[7] != " ") or \
           (board[2] == board[5] == board[8] != " ") or \
           (board[3] == board[6] == board[9] != " ") or \
           (board[1] == board[5] == board[9] != " ") or \
           (board[3] == board[5] == board[7] != " ")

def checkWhichMarkWon(mark):
    return (board[1] == board[2] == board[3] == mark) or \
           (board[4] == board[5] == board[6] == mark) or \
           (board[7] == board[8] == board[9] == mark) or \
           (board[1] == board[4] == board[7] == mark) or \
           (board[2] == board[5] == board[8] == mark) or \
           (board[3] == board[6] == board[9] == mark) or \
           (board[1] == board[5] == board[9] == mark) or \
           (board[3] == board[5] == board[7] == mark)

def checkDraw():
    for key in board.keys():
        if board[key] == " ":
            return False
    return True

def playerMove():
    bestScore = -800
    bestMove = 0
    for key in board.keys():
        if board[key] == " ":
            board[key] = computer
            score = minimax(board, False)
            board[key] = " "
            if score > bestScore:
                bestScore = score
                bestMove = key
    insertLetter(computer, bestMove)

def humanMove():
    position = int(input("Enter position (1-9): "))
    insertLetter(player, position)

def minimax(board, isMaximizing):
    if checkWhichMarkWon(computer):
        return 1
    elif checkWhichMarkWon(player):
        return -1
    elif checkDraw():
        return 0

    if isMaximizing:
        bestScore = -800
        for key in board.keys():
            if board[key] == " ":
                board[key] = computer
                score = minimax(board, False)
                board[key] = " "
                bestScore = max(score, bestScore)
        return bestScore
    else:
        bestScore = 800
        for key in board.keys():
            if board[key] == " ":
                board[key] = player
                score = minimax(board, True)
                board[key] = " "
                bestScore = min(score, bestScore)
        return bestScore

# Game loop
printBoard(board)
while not checkWin():
    humanMove()
    playerMove()
