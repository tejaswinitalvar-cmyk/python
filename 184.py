# Tic-Tac-Toe Game using python programming language

board = [str(i) for i in range(1, 10)]

def display_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

def check_winner(player):
    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] == player:
            return True

    return False


print("Welcome to Tic-Tac-Toe!")

current_player = "X"
turns = 0

while turns < 9:

    display_board()

    print("Player", current_player)

    choice = input("Choose a position (1-9): ")

    if not choice.isdigit() or not 1 <= int(choice) <= 9:
        print("Invalid position! Try again.")
        continue

    position = int(choice) - 1

    if board[position] in ["X", "O"]:
        print("Position already occupied! Try again.")
        continue

    board[position] = current_player
    turns += 1

    if check_winner(current_player):
        display_board()
        print("Player", current_player, "wins!")
        break

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

else:
    display_board()
    print("It's a Draw!")
