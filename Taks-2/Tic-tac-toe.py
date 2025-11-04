"""

Play in terminal. Choose whether you want to play as X or O and who goes first.

Features:
 - 3x3 board printed in ASCII
 - Human vs AI gameplay
 
 - Input validation and friendly prompts
"""

import math
import copy

EMPTY = ' '
PLAYER_X = 'X'
PLAYER_O = 'O'

class TicTacToe:
    def __init__(self):
        # board: list of 9 cells (0..8)
        self.board = [EMPTY] * 9

    def display(self):
        b = self.board
        rows = [f" {b[0]} | {b[1]} | {b[2]} ",
                "---+---+---",
                f" {b[3]} | {b[4]} | {b[5]} ",
                "---+---+---",
                f" {b[6]} | {b[7]} | {b[8]} "]
        print('\n'.join(rows))

    def legal_moves(self):
        return [i for i, v in enumerate(self.board) if v == EMPTY]

    def make_move(self, index, player):
        if self.board[index] != EMPTY:
            raise ValueError('Cell not empty')
        self.board[index] = player

    def undo_move(self, index):
        self.board[index] = EMPTY

    def winner(self):
        b = self.board
        lines = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]
        for a,b_,c in lines:
            if b[a] == b[b_] == b[c] and b[a] != EMPTY:
                return b[a]
        if EMPTY not in b:
            return 'Draw'
        return None

    def is_terminal(self):
        return self.winner() is not None


# Minimax with alpha-beta pruning

def minimax(board: TicTacToe, depth: int, maximizing_player: bool, ai_player: str, human_player: str, alpha=-math.inf, beta=math.inf):
    result = board.winner()
    if result == ai_player:
        return 10 - depth, None  # prefer faster wins
    elif result == human_player:
        return depth - 10, None  # prefer slower losses
    elif result == 'Draw':
        return 0, None

    if maximizing_player:
        max_eval = -math.inf
        best_move = None
        for move in board.legal_moves():
            board.make_move(move, ai_player)
            eval_score, _ = minimax(board, depth + 1, False, ai_player, human_player, alpha, beta)
            board.undo_move(move)
            if eval_score > max_eval:
                max_eval = eval_score
                best_move = move
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break
        return max_eval, best_move
    else:
        min_eval = math.inf
        best_move = None
        for move in board.legal_moves():
            board.make_move(move, human_player)
            eval_score, _ = minimax(board, depth + 1, True, ai_player, human_player, alpha, beta)
            board.undo_move(move)
            if eval_score < min_eval:
                min_eval = eval_score
                best_move = move
            beta = min(beta, eval_score)
            if beta <= alpha:
                break
        return min_eval, best_move


def ai_move(game: TicTacToe, ai_player: str, human_player: str):
    _, move = minimax(game, 0, True, ai_player, human_player)
    return move


def parse_human_input(user_str, legal):
    user_str = user_str.strip()
    if user_str.isdigit():
        v = int(user_str) - 1
        if v in legal:
            return v
        else:
            return None
    # allow coordinate style like "1 1" or "1,1" or "r1c1"
    # map positions from 1..9 for user convenience
    return None


def main():
    print('Welcome to Tic-Tac-Toe!')
    game = TicTacToe()

    # Choose side
    while True:
        side = input('Do you want to be X or O? (X goes first) [X/O]: ').strip().upper()
        if side in ('X', 'O'):
            human = side
            ai = PLAYER_O if human == PLAYER_X else PLAYER_X
            break
        print('Please enter X or O.')

    # Who goes first?
    while True:
        first = input('Who moves first? [H]uman or [A]I (default Human): ').strip().upper()
        if first == '' or first.startswith('H'):
            turn = 'H'
            break
        elif first.startswith('A'):
            turn = 'A'
            break
        else:
            print('Enter H or A (or press Enter for Human).')

    print('\nBoard positions are numbered 1..9 as follows:')
    print(' 1 | 2 | 3\n---+---+---\n 4 | 5 | 6\n---+---+---\n 7 | 8 | 9')
    print('\nLet\'s play!')

    while True:
        game.display()
        if game.is_terminal():
            res = game.winner()
            if res == 'Draw':
                print('\nIt\'s a draw!')
            else:
                print(f"\nPlayer {res} wins!")
            break

        if turn == 'H':
            legal = game.legal_moves()
            while True:
                user = input('\nYour move (1-9): ')
                move = parse_human_input(user, legal)
                if move is None:
                    print('Invalid move. Enter a number 1-9 for an empty cell.')
                    continue
                try:
                    game.make_move(move, human)
                except ValueError:
                    print('That cell is already taken. Choose another.')
                    continue
                break
            turn = 'A'
        else:
            print('\nAI is thinking...')
            move = ai_move(game, ai, human)
            # If minimax returns None (shouldn't happen), pick first legal
            if move is None:
                move = game.legal_moves()[0]
            game.make_move(move, ai)
            print(f'AI played at position {move + 1}')
            turn = 'H'

    print('\nFinal board:')
    game.display()
    print('Thanks for playing!')

if __name__ == '__main__':
    main()
