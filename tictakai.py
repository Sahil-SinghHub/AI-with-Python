import numpy

# Initialize the board
board = numpy.array([["-","-","-"],["-","-","-"],["-","-","-"]])
human = 'X'
ai = 'O'

def row_check():
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != '-':
            return True
    return False

def col_check():
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != '-':
            return True
    return False

def diag_check():
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != '-':
        return True
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != '-':
        return True
    return False

def check_winner():
    if row_check() or col_check() or diag_check():
        return True
    return False

def evaluate():
    """Score the board for minimax."""
    if row_check() or col_check() or diag_check():
        # Check who won
        for player in [human, ai]:
            if (any(all(cell == player for cell in row) for row in board) or
                any(all(board[r][c] == player for r in range(3)) for c in range(3)) or
                all(board[i][i] == player for i in range(3)) or
                all(board[i][2-i] == player for i in range(3))):
                return 10 if player == ai else -10
    return 0  # No winner yet or draw

def moves_left():
    return any("-" in row for row in board)

def minimax(is_maximizing):
    score = evaluate()

    # Terminal conditions
    if score == 10 or score == -10:
        return score
    if not moves_left():
        return 0  # draw

    if is_maximizing:
        best_score = -1000
        for i in range(3):
            for j in range(3):
                if board[i][j] == '-':
                    board[i][j] = ai
                    best_score = max(best_score, minimax(False))
                    board[i][j] = '-'
        return best_score
    else:
        best_score = 1000
        for i in range(3):
            for j in range(3):
                if board[i][j] == '-':
                    board[i][j] = human
                    best_score = min(best_score, minimax(True))
                    board[i][j] = '-'
        return best_score

def best_move():
    best_score = -1000
    move = (-1, -1)

    for i in range(3):
        for j in range(3):
            if board[i][j] == '-':
                board[i][j] = ai
                score = minimax(False)
                board[i][j] = '-'
                if score > best_score:
                    best_score = score
                    move = (i, j)
    return move

def play():
    for turn in range(9):
        if turn % 2 == 0:  # Human turn
            print("Your Turn (X)")
            while True:
                row = int(input("Enter the row (1 to 3): "))
                col = int(input("Enter the column (1 to 3): "))
                if 1 <= row <= 3 and 1 <= col <= 3 and board[row - 1][col - 1] == '-':
                    board[row - 1][col - 1] = human
                    break
                else:
                    print("Invalid move, try again.")
        else:  # AI turn
            print("AI's Turn (O)")
            i, j = best_move()
            board[i][j] = ai

        print(numpy.matrix(board))

        if check_winner():
            winner = ai if turn % 2 else human
            print(winner, "wins!")
            return

    print("Match Draw")

def main():
    print("Welcome to Tic Tac Toe!")
    play()

if __name__ == "__main__":
    main()