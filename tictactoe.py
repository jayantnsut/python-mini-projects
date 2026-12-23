def print_board(board):
    print()
    for i in range(0,9,3):
        print(f"{board[i]} | {board[i+1]} | {board[i+2]}")
        if i < 6: 
            print("---------")
    print()

def check_winner(board, player):
    win_patterns = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]               # Diagonals
    ]
    return any(all(board[idx] == player for idx in pattern) for pattern in win_patterns)
def play_game():
    board = [str(i) for i in range(1, 10)]
    current_player = 'X'

    print("Welcome to Tic Tac Toe!")
    print_board(board)

    while True:
        move = input(f"player {current_player}, chhose a position (1-9): ").strip()

        if not move.isdigit() or not (1 <= int(move) <= 9):
            print("Invalid input. Please enter a number between 1 and 9.")
            continue
        idx = int(move) - 1
        if board[idx] in ['x', 'o']:
            print("Position already taken. Choose another.")
            continue

        board[idx] = current_player
        print_board(board)

        if check_winner(board, current_player):
            print(f"player {current_player} wins!")
            break

        if all(cell in ['x', 'o'] for cell in board):
            print("It's a tie!")
            break

        # Switch players
        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    play_game()
