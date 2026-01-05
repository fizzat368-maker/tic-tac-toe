prune_count = 0

def print_board(board): #display_board
    print("\n")
    for i in range(3):  #loop_each_row
        row = "" 
        for j in range(3):  #loop_each_column
            cell = board[i][j]  #get_value
            if cell == ' ':  #if_empty_show_dot
                row += " . "
            else:  #show_X_or_O
                row += f" {cell} " #add_the_value_at_cell_in_row
            if j < 2:  #vertical_separator
                row += "|"
        print(row)  
        if i < 2:  #horizontal_separator
            print("---+---+---")
    print("\n")


def check_winner(board): #state_check
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] != ' ':  #all_three_cells_in_row_are_same_and_not_empty
            if board[row][0] == 'X':  #all_X
                return 1  #return_+1
            else:  #all_O
                return -1  #return_-1
    
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != ' ':  #all_three_cells_in_column_are_same_and_not_empty
            if board[0][col] == 'X':  #all_X
                return 1  #X_wins
            else:  #all_O
                return -1  #O_wins
    
    #_Check_diagonal_from_top-left_to_bottom-right
    if board[0][0] == board[1][1] == board[2][2] != ' ':  #_All_three_diagonal_cells_are_same_and_not_empty
        if board[0][0] == 'X':  #_If_they're_all_X
            return 1  #_X_wins
        else:  #_If_they're_all_O
            return -1  #_O_wins
    
    if board[0][2] == board[1][1] == board[2][0] != ' ':  #all_three_diagonal_cells_are_same_and_not_empty
        if board[0][2] == 'X':  #all_X
            return 1  #X_wins
        else:  #all_O
            return -1  #O_wins
    return 0  #_could_be_draw_or_game_still_on_No_winner_found

def is_full(board): #check_if_no_spaces
    for row in range(3):
        for col in range(3):
            if board[row][col] == ' ':  #_If_any_spaces
                return False  #not_full
    return True  #board_is_full
  
def is_game_over(board): 
    won = check_winner(board) 
    if won!= 0:  #either_+1_or_-1
        return True  #over
    if is_full(board):  #board_full
        return True  #over
    return False  #ongoing

def get_empty_cells(board): 
    empty = [] 
    for row in range(3):  
        for col in range(3):  
            if board[row][col] == ' ':  #if_cell_empty
                empty.append((row, col))  #_Add_pos_to_list
    return empty  #return_all_empty_positions


def minimax(board, is_maximizing): #minimax_algo
    #X_tries_to_max,O_tries_to_min
    winner = check_winner(board) #chekc_if_game_over
    if winner != 0:  #if_won
        return winner  #return_+1_for_X_-1_for_O
    
    if is_full(board):  #draw
        return 0 
    
    if is_maximizing:  #X_is_maximizing_player
        best_score = -float('inf')  #-_infinity
        for row, col in get_empty_cells(board):  
            board[row][col] = 'X'  #make_the_move
            score = minimax(board, False)  #recursively_evaluate_this_move_(now_it's_O's_turn)
            board[row][col] = ' '  #undo_the_move
            best_score = max(best_score, score)
        return best_score #the_best_it_can_get
    
    else:  #it_is_O's_turn_minimizing_player
        best_score = float('inf')  #worst_possible_score_for_minimizer_+_infinity
        for row, col in get_empty_cells(board): 
            board[row][col] = 'O'  #make_the_move
            score = minimax(board, True)  #recursively_evaluate_this_move_(now_it's_X's_turn)
            board[row][col] = ' '  #undo_the_move
            best_score = min(best_score, score)  #track_best_score
        return best_score #best_O_can_get

def alphabeta(board, alpha, beta, is_maximizing): #alpha_beta_algo
    global prune_count
    winner = check_winner(board)  #check_if_game_over
    if winner != 0:  
        return winner  #return_+1_for_X_win,_-1_for_O_win
    
    if is_full(board): 
        return 0  #draw
    
    if is_maximizing:  #X_is_maximizing
        best_score = -float('inf')  #-_infinity

        empty_cells = get_empty_cells(board)
        total_moves = len(empty_cells)
        for index, (row, col) in enumerate(empty_cells):
            board[row][col] = 'X' 
            score = alphabeta(board, alpha, beta, False)  #recursively_evaluate_O's_turn
            board[row][col] = ' '  #undo_the_move
            best_score = max(best_score, score)  #update
            alpha = max(alpha, best_score)  #update_alpha
            if beta <= alpha:  
                prune_count += (total_moves - index - 1)  #count_all_remaining_branches_that_are_skipped
                break  #prune_this_branch
        return best_score  #for_X
    
    else:  #O_turn
        best_score = float('inf')  #worst_possible_score_for_minimizer
        empty_cells = get_empty_cells(board)
        total_moves = len(empty_cells)
        
        for index, (row, col) in enumerate(empty_cells): #both_index_and_valueWAAAA               
            board[row][col] = 'O' 
            score = alphabeta(board, alpha, beta, True)  #recursively_evaluate_(X's_turn)
            board[row][col] = ' '
            best_score = min(best_score, score)
            beta = min(beta, best_score)  #_Update_beta_best_for_minimizer
            if beta <= alpha:  
                prune_count += (total_moves - index - 1)  #count_all_remaining_branches_that_are_skipped
                break  #prune_this_branch
        return best_score  #best_for_O
        print("{prune count}")
def get_best_move_minimax(board): #ai_move_selection
    best_score = -float('inf')  #worst_possible
    best_move = None
    
    for row, col in get_empty_cells(board):
        board[row][col] = 'X'
        score = minimax(board, False)  #Evaluate_this_move_(O's_turn_next)
        board[row][col] = ' '  #undo_the_move
        
        if score > best_score:  #if_better_than_previous_best
            best_score = score  
            best_move = (row, col)
    
    return best_move

def get_best_move_alphabeta(board):
    global prune_count 
    prune_count = 0 
    
    best_score = -float('inf')  #worst_possible_score
    best_move = None 
    alpha = -float('inf')  #initialize_alpha
    beta = float('inf')  #initialize_beta
    
    for row, col in get_empty_cells(board): 
        board[row][col] = 'X'  
        score = alphabeta(board, alpha, beta, False)  #evaluate_this_move_with_Alpha-Beta
        board[row][col] = ' '  #undo_the_move
        
        if score > best_score: 
            best_score = score  
            best_move = (row, col)  
        
        alpha = max(alpha, best_score)

    return best_move

def get_human_move(board): #get_and_validate_human_move
    while True:  #until_get_a_valid_move
        try:
            print("Your turn (You are 'O')")
            row = int(input("Enter row (0-2): "))  
            col = int(input("Enter column (0-2): "))
            
            if row < 0 or row > 2 or col < 0 or col > 2:  #check_if_row_and_col_are_in_range
                print("Error. Invalid input move, please enter in range 0-2")
                continue  #ask_again
            
            if board[row][col] != ' ':  #check_if_already_occupied
                print("Oopsie, this cell is already filled, choose another one")
                continue  #ask_again
            
            return (row, col)
        
        except ValueError:  #if_user_enters_non-integer_input
            print("Hyeee, Enter numbers only, this is invalid input")

def play_game(): #main_game_loop
    print("================================")
    print("Welcome to Tic-Tac-Toe by Fizza")
    print("You are O and AI is X")
    print("================================") 

    print("\nChoose AI algorithm:")
    print("1. Minimax (explores all moves)")
    print("2. Alpha Beta Pruning (optimized, faster)")
    
    while True:  #until_valid
        choice = input("\nEnter choice (1 or 2): ")
        if choice == '1':
            use_alphabeta = False
            print("\nYou chose: Minimax Algo")
            break
        elif choice == '2':
            use_alphabeta = True 
            print("\nYou chose: AlphaBeta Pruning Algo")
            break
        else:
            print("Invalid choice... Please enter 1 or 2")
    

    board = [[' ' for _ in range(3)] for _ in range(3)]  #3x3_board_filled_with_spaces
    
    print("\nstarting... You O go first.")
    print_board(board)  #show_empty_board
    
    while not is_game_over(board):
        row, col = get_human_move(board)  
        board[row][col] = 'O'  #place_O_on_the_board
        print(f"\nYou placed O at ({row}, {col})")
        print_board(board)  #show_updated_board
        
        if is_game_over(board):
            break  #exit_loop_if_over
        
        print("AI is thinking......")
        if use_alphabeta: 
            move = get_best_move_alphabeta(board) 
        else:  #if_minimax
            move = get_best_move_minimax(board) 
        
        if move: 
            row, col = move
            board[row][col] = 'X'  #X_on_the_board
            print(f"AI placed X at pos ({row}, {col})")
            print_board(board)  #show_updated_board
    

    print("================================")
    print("GAME OVER...")
    print("================================")
    
    winner = check_winner(board)
    if winner == 1:  #If_X_won
        print("OOPSSS TRY AGAIN, AI X WINS!")
    elif winner == -1:  #_If_O_won
        print("Congratulations You O won!")
    else:  #_If_it's_a_draw
        print("It's a draw! Well played!")
    print(prune_count)
    print("\n")

if __name__ == "__main__":
    play_game()
