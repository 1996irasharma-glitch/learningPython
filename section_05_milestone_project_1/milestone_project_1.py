#we need to create a game where 2 players sitting at the same computer are able to play tic tac toe
#the board should be printed out each time a player makes a move
#you should be able to accept input of the player and then make symbols accordingly
#we are going to use be using our numpad as refrence of the tic tac toe board
#We need to print a board.
#Take in player input.
#Place their input on the board.
#Check if the game is won,tied, lost, or ongoing.
#Repeat c and d until the game has been won or tied.
#Ask if players want to play again.

#display of the board
def display_board(board):
    print(board[7]+'|'+board[8]+'|'+board[9])
    print('----------------')
    print(board[4]+'|'+board[5]+'|'+board[6])
    print('----------------')
    print(board[1]+'|'+board[2]+'|'+board[3])

#ask player 1 to pick X or O
def player_input():
    marker = ''
    while marker not in ['X', 'O']:
        marker = input('Player 1, choose X or O: ').upper()
    
    if marker == 'X':
        return ('X', 'O')
    else:
        return ('O', 'X')
#a function that takes in the board, a marker (X or O), and a desired position (number 1-9) and assigns it to the board
def place_marker(board, marker, position):
    board[position] = marker

#a function that takes in a board and checks to see if someone has won
def win_check(board, mark):
    return ((board[7] == mark and board[8] == mark and board[9] == mark) or  # top row
            (board[4] == mark and board[5] == mark and board[6] == mark) or  # mid row
            (board[1] == mark and board[2] == mark and board[3] == mark) or  # bot row
            (board[7] == mark and board[4] == mark and board[1] == mark) or  # left col
            (board[8] == mark and board[5] == mark and board[2] == mark) or  # mid col
            (board[9] == mark and board[6] == mark and board[3] == mark) or  # right col
            (board[7] == mark and board[5] == mark and board[3] == mark) or  # diagonal
            (board[9] == mark and board[5] == mark and board[1] == mark))    # diagonal

#a function that uses the random module to randomly decide which player goes first
import random

def choose_first():
    if random.randint(0, 1) == 0:
        return 'Player 2'
    else:
        return 'Player 1'

#a function that returns a boolean indicating whether a space on the board is freely available

def space_check(board, position):
    return board[position] == ' '

#a function that checks if the board is full and returns a boolean value. True if full, False otherwise.
def full_board_check(board):
    for i in range(1, 10):
        if space_check(board, i):
            return False
    return True

#a function that asks for a player's next position (as a number 1-9) and then uses the function from step 6 to check if that space is available. If it is, then return the position for later use.
def player_choice(board):
    position = 0
    while position not in [1,2,3,4,5,6,7,8,9] or not space_check(board, position):
        position = int(input('Choose a position (1-9): '))
    return position

#a function that asks the player if they want to play again and returns a boolean True if they do want to play again.
def replay():
    return input('Play again? (Y or N): ').upper().startswith('Y')

#putting it all together

print('Welcome to Tic Tac Toe!')

while True:
    # Setup
    the_board = [' '] * 10          # list of 10 spaces, index 0 ignored
    player1_marker, player2_marker = player_input()
    turn = choose_first()
    print(turn + ' will go first.')
    
    play_game = input('Ready to play? (Y or N): ').upper()
    if play_game == 'Y':
        game_on = True
    else:
        game_on = False

    while game_on:
        if turn == 'Player 1':
            # Player 1's turn
            display_board(the_board)
            position = player_choice(the_board)
            place_marker(the_board, player1_marker, position)
            
            if win_check(the_board, player1_marker):
                display_board(the_board)
                print('Player 1 has won!')
                game_on = False
            elif full_board_check(the_board):
                display_board(the_board)
                print("It's a tie!")
                break
            else:
                turn = 'Player 2'
        
        else:
            # Player 2's turn
            display_board(the_board)
            position = player_choice(the_board)
            place_marker(the_board, player2_marker, position)
            
            if win_check(the_board, player2_marker):
                display_board(the_board)
                print('Player 2 has won!')
                game_on = False
            elif full_board_check(the_board):
                display_board(the_board)
                print("It's a tie!")
                break
            else:
                turn = 'Player 1'
    
    if not replay():
        break