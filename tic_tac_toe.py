board = [" " for x in range(9)]

def print_board():
    print(board[0] + "|" + board[1] + "|" + board[2])
    print("-+-+-")
    print(board[3] + "|" + board[4] + "|" + board[5])
    print("-+-+-")
    print(board[6] + "|" + board[7] + "|" + board[8])

while True:
    print_board()
    
    move = int(input("Choose position (0-8): "))
    
    if board[move] == " ":
        board[move] = "X"
    else:
        print("Already filled")