from components import initialise_board, create_battleships, place_battleships

def attack(coordinates, board, battleships):
    """
    Attacks a given coordinate on the board.

    Args:
    coordinates (tuple): The (x, y) coordinates of the attack.
    board (list): The game board where ships are placed.
    battleships (dict): A dictionary containing ship names as keys and their sizes as values.

    Returns:
    tuple: A message indicating the result of the attack ('Hit!', 'Miss!', 'Sunk!') 
           and the updated battleships dictionary.
    """
    space = board[coordinates[1]][coordinates[0]]  # Get the ship at the specified coordinates
    if space is not None:  # If there is a ship in that space
        battleships[space] -= 1  # Reduce the size of the ship
        if battleships[space] == 0:  # If the ship has been fully sunk
            return 'Sunk!', battleships

        return 'Hit!', battleships  # If the ship is hit but not sunk
    return 'Miss!', battleships  # If no ship is at the given coordinates


def cli_coordinates_input():
    """
    Prompts the user to input coordinates in the form of "x,y".

    Returns:
    tuple: A tuple containing the (x, y) coordinates as integers.
    """
    while True:
        user_input = input("Please input coordinates separated by a comma (x,y):")
        
        # Check if the input contains exactly two values separated by a comma
        if ',' not in user_input:
            print("Invalid input! Please enter coordinates in the form 'x,y'.")
            continue
        
        # Try to split and convert the values to integers
        try:
            user_input = [int(x.strip()) for x in user_input.split(',')]  # Split and strip whitespace
            if len(user_input) != 2:
                raise ValueError("There must be exactly two values separated by a comma.")
            coordinates = (user_input[0], user_input[1])  # Return the coordinates as a tuple
            return coordinates
        except ValueError as e:
            print(f"Invalid input! {e} Please make sure you enter two integers separated by a comma.")


def showboard(board, past_moves=None):
    """
    Displays the current state of the game board.

    Args:
    board (list): The game board to be displayed.
    past_moves (list): A list of past moves (optional). Default is an empty list.

    Prints the board with ships represented by 'S', past moves by 'X', and empty spaces by ' '.
    """
    if past_moves is None:
        past_moves = []  # Initialize past_moves if not provided
    # Replace None with ' ' for empty spaces and ships with 'S'
    board = [[' ' if column is None else 'S' for column in row] for row in board]
    
    # Mark past moves on the board with 'X'
    for move in past_moves:
        board[move[0]][move[1]] = 'X'
    
    # Prepare the board for display, joining each row with '|'
    display_board = ['|'.join(row) for row in board]
    
    print('Your Board:')
    # Print the board with separator lines between rows
    print(f'\n{"-" * len(display_board[0])}\n'.join(display_board))


def simple_game_loop():
    """
    Runs a simple game loop for a Battleship game.

    The loop continues until all ships are sunk. The user inputs coordinates to attack,
    and the board is updated accordingly.
    """
    print("Welcome to Battleships")
    board = initialise_board()  # Initialize the game board
    battleships = create_battleships()  # Create the battleships dictionary
    board = place_battleships(board, battleships)  # Place ships on the board

    game_over = False  # Game is not over initially
    while not game_over:  # Continue until the game is over
        coordinates = cli_coordinates_input()  # Get the user's attack coordinates
        message, battleships = attack(coordinates, board, battleships)  # Attack the board and get the result
        print(message)  # Print the result of the attack

        # Check if all battleships have been sunk
        if all(value == 0 for value in battleships.values()):
            game_over = True
            print("GAME OVER")  # Print game over message when all ships are sunk


if __name__ == "__main__":
    simple_game_loop()  # Start the simple game loop