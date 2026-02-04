import math
import random

HUMAN = 'O'
AI = 'X'
EMPTY = ' '

def create_board():
    return [EMPTY] * 9

def print_board(board):
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")

def available_moves(board):
    return [i for i, v in enumerate(board) if v == EMPTY]

def winner(board):
    win_patterns = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    for a, b, c in win_patterns:
        if board[a] == board[b] == board[c] != EMPTY:
            return board[a]
    if EMPTY not in board:
        return 'DRAW'
    return None

def minimax(board, depth, is_maximizing, alpha=-math.inf, beta=math.inf,
            use_alpha_beta=True, max_depth=None):
    result = winner(board)
    if result == AI:
        return 10 - depth
    elif result == HUMAN:
        return depth - 10
    elif result == 'DRAW':
        return 0
    if max_depth is not None and depth >= max_depth:
        return 0
    if is_maximizing:
        best_val = -math.inf
        for move in available_moves(board):
            board[move] = AI
            value = minimax(board, depth + 1, False, alpha, beta,
                            use_alpha_beta, max_depth)
            board[move] = EMPTY
            best_val = max(best_val, value)
            if use_alpha_beta:
                alpha = max(alpha, best_val)
                if beta <= alpha:
                    break
        return best_val
    else:
        best_val = math.inf
        for move in available_moves(board):
            board[move] = HUMAN
            value = minimax(board, depth + 1, True, alpha, beta,
                            use_alpha_beta, max_depth)
            board[move] = EMPTY
            best_val = min(best_val, value)
            if use_alpha_beta:
                beta = min(beta, best_val)
                if beta <= alpha:
                    break
        return best_val

def best_move(board, difficulty='hard', use_alpha_beta=True):
    moves = available_moves(board)
    if difficulty == 'easy':
        return random.choice(moves)
    elif difficulty == 'medium':
        max_depth = 2
    else:
        max_depth = None
    best_val = -math.inf
    best_moves = []
    for move in moves:
        board[move] = AI
        move_val = minimax(board, 0, False,
                           use_alpha_beta=use_alpha_beta,
                           max_depth=max_depth)
        board[move] = EMPTY
        if move_val > best_val:
            best_val = move_val
            best_moves = [move]
        elif move_val == best_val:
            best_moves.append(move)
    return random.choice(best_moves)

def human_turn(board):
    moves = available_moves(board)
    while True:
        try:
            pos = int(input(f"Enter your move (1-9): ")) - 1
            if pos in moves:
                board[pos] = HUMAN
                break
            else:
                print("Invalid move. Try again.")
        except ValueError:
            print("Please enter a number between 1 and 9.")

def ai_turn(board):
    print("Computer is thinking...")
    move = best_move(board, difficulty=ai_difficulty,
                     use_alpha_beta=use_alpha_beta)
    board[move] = AI

def play_game():
    board = create_board()
    current_player = AI if random.choice([True, False]) else HUMAN
    print(f"\nTic-Tac-Toe: You are {HUMAN}, Computer is {AI}")
    print(f"AI difficulty: {ai_difficulty}, alpha-beta: {use_alpha_beta}")
    while True:
        print_board(board)
        if current_player == HUMAN:
            human_turn(board)
        else:
            ai_turn(board)
        result = winner(board)
        if result is not None:
            print_board(board)
            if result == 'DRAW':
                print("Game over! It's a draw.")
            elif result == HUMAN:
                print("Congratulations! You win.")
            else:
                print("Computer wins!")
            break
        current_player = HUMAN if current_player == AI else AI

if __name__ == '__main__':
    ai_difficulty = input("Choose difficulty (easy/medium/hard): ").strip().lower()
    if ai_difficulty not in ['easy', 'medium', 'hard']:
        ai_difficulty = 'hard'
    ab_choice = input("Use alpha-beta pruning? (y/n): ").strip().lower()
    use_alpha_beta = (ab_choice != 'n')
    play_game()