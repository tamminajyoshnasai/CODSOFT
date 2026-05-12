board = [" " for _ in range(9)]

def print_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

def check_winner(player):
    winning_positions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for positions in winning_positions:
        if all(board[pos] == player for pos in positions):
            return True

    return False

def board_full():
    return " " not in board

print("Welcome to Tic Tac Toe!")
print("You are X and Computer is O")

while True:

    print_board()

    try:
        move = int(input("Enter position (1-9): ")) - 1

        if move < 0 or move > 8:
            print("Invalid position!")
            continue

        if board[move] != " ":
            print("Position already taken!")
            continue

        board[move] = "X"

    except:
        print("Enter numbers only!")
        continue

    if check_winner("X"):
        print_board()
        print("Congratulations! You win!")
        break

    if board_full():
        print_board()
        print("It's a draw!")
        break

    # Computer Move
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            break

    if check_winner("O"):
        print_board()
        print("Computer wins!")
        break

    if board_full():
        print_board()
        print("It's a draw!")
        break