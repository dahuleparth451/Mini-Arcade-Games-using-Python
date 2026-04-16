
board = {
    1: ' ', 2: ' ', 3: ' ',
    4: ' ', 5: ' ', 6: ' ',
    7: ' ', 8: ' ', 9: ' '
}

def print_board(board):
    
    print("\n")
    print(board[1] + ' | ' + board[2] + ' | ' + board[3])
    print('---------')
    print(board[4] + ' | ' + board[5] + ' | ' + board[6])
    print('---------')
    print(board[7] + ' | ' + board[8] + ' | ' + board[9])
    print("\n")

def check_win(player):
  
    
    winning_combinations = [
        [1, 2, 3], [4, 5, 6], [7, 8, 9], 
        [1, 4, 7], [2, 5, 8], [3, 6, 9], 
        [1, 5, 9], [3, 5, 7]             
    ]
    for combo in winning_combinations:
        if all(board[pos] == player for pos in combo):
            return True
    return False

def check_draw():
 
    for key in board.keys():
        if board[key] == ' ':
            return False
    return True

def is_space_free(position):
 
    return board[position] == ' '

def player_move(player):

    while True:
        try:
            move = int(input(f"{player}'s turn. Choose a position (1-9): "))
            if move >= 1 and move <= 9:
                if is_space_free(move):
                    board[move] = player
                    break
                else:
                    print("This space is already taken. Try again.")
            else:
                print("Invalid input. Please choose a number between 1 and 9.")
        except ValueError:
            print("Wrong input! Please enter a number.")

def play_game():
    
    current_player = 'X'
    game_running = True

    print("Welcome to Tic Tac Toe!")
    print("Positions are numbered 1-9 as follows:")
    print("1 | 2 | 3")
    print("--+---+--")
    print("4 | 5 | 6")
    print("--+---+--")
    print("7 | 8 | 9")

    while game_running:
        print_board(board)
        player_move(current_player)

        if check_win(current_player):
            print_board(board)
            print(f"Game Over! {current_player} has won!")
            game_running = False
        elif check_draw():
            print_board(board)
            print("Game Over! It's a draw!")
            game_running = False
        
        # Switch turns
        if game_running:
            if current_player == 'X':
                current_player = 'O'
            else:
                current_player = 'X'

if __name__ == "__main__":
    play_game()

