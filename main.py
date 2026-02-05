"""
Tic Tac Toe - 2 Player Console Version
A classic game implemented in Python with a focus on clean code structure.
"""

from typing import List

# Constants for game pieces
PLAYER_X = "X"
PLAYER_O = "O"
EMPTY = " "


def display_board(board: List[str]) -> None:
    """
    Displays the current state of the Tic Tac Toe board.
    """
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")


def check_win(board: List[str], player: str) -> bool:
    """
    Checks if the specified player has won the game.

    Args:
        board: The current game board list.
        player: The player symbol to check ('X' or 'O').

    Returns:
        True if the player has won, False otherwise.
    """
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]  # Diagonals
    ]

    for condition in win_conditions:
        if (board[condition[0]] == board[condition[1]] ==
                board[condition[2]] == player):
            return True
    return False


def check_tie(board: List[str]) -> bool:
    """Checks if the game is a tie (no empty spots left)."""
    return EMPTY not in board


def get_valid_input(player: str, board: List[str]) -> int:
    """
    Prompts the user for input and validates it.

    Returns:
        The valid index (0-8) for the board array.
    """
    while True:
        try:
            choice = int(input(f"Player {player}, pick a spot (1-9): "))
            if 1 <= choice <= 9:
                if board[choice - 1] == EMPTY:
                    return choice - 1
                else:
                    print("That spot is already taken. Try again.")
            else:
                print("Number out of range. Pick 1-9.")
        except ValueError:
            print("Invalid input. Enter a number 1-9.")


def main() -> None:
    """Main game loop."""
    print("Welcome to Tic Tac Toe!")

    board = [EMPTY] * 9
    is_x_turn = True
    game_running = True

    display_board(board)

    while game_running:
        current_player = PLAYER_X if is_x_turn else PLAYER_O

        # Get validated move
        move_index = get_valid_input(current_player, board)
        board[move_index] = current_player

        display_board(board)

        # Check game state
        if check_win(board, current_player):
            print(f"Player {current_player} wins! 🎉")
            game_running = False
        elif check_tie(board):
            print("It's a tie! 🤝")
            game_running = False
        else:
            # Switch player
            is_x_turn = not is_x_turn


if __name__ == "__main__":
    main()