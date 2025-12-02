import random
from components import initialise_board, create_battleships, place_battleships
from game_engine import cli_coordinates_input, attack, showboard

def generate_attack(board=initialise_board(10), past_attacks=None, algorithm='simple'):
    """
    Generates an attack for the AI player based on the specified algorithm.

    Args:
    board (list): The game board to attack (default is a 10x10 board).
    past_attacks (list): A list of previously attempted coordinates (default is an empty list).
    algorithm (str): The attack strategy to use (default is 'simple').

    Returns:
    tuple: The (x, y) coordinates of the attack and the updated past attacks list.
    """
    if past_attacks is None:
        past_attacks = []  # Initialize past attacks if not provided
    options = {'simple': basic_attack}  # Attack strategies available
    return options[algorithm](past_attacks, board)  # Call the appropriate attack strategy


def ai_opponent_game_loop(names=["Player1", "AI"]):
    """
    Runs the main game loop for a Battleships game between a player and an AI.

    Args:
    names (list): A list of player names (default is ['Player1', 'AI']).

    This function manages the alternating turns between the player and the AI,
    displays the board, and checks for the game winner.
    """
    print("Welcome to Battleships vs AI")
    
    # Create battleships and initialize players
    ships = create_battleships()
    players[names[0]] = [place_battleships(initialise_board(), ships, "custom"), ships]
    players[names[1]] = [place_battleships(initialise_board(), ships, "custom"), ships]
    
    winner = None
    past_attacks = []  # List to track past attack coordinates

    # Main game loop, continues until there is a winner
    while winner is None:
        for player in players:
            if player == "AI":  # AI's turn
                coordinates, past_attacks = generate_attack(players["AI"][0], past_attacks)
                message, players["Player1"][1] = attack(coordinates, players["Player1"][0], players["Player1"][1])
                print("The AI", message, "at", coordinates)

            else:  # Player's turn
                showboard(players["Player1"][0], past_attacks)  # Display the player's board
                coordinates = cli_coordinates_input()  # Get player's input for attack coordinates
                message, players["AI"][1] = attack(coordinates, players["AI"][0], players["AI"][1])
                print("You", message, "at", coordinates)

            # Check if either player has lost all their ships
            if all(value == 0 for value in (players["AI"][1]).values()):
                winner = "Player1"  # Player wins
                break
            elif all(value == 0 for value in (players["Player1"][1]).values()):
                winner = "AI"  # AI wins
                break

    # Announce the winner
    if winner == "AI":
        print("GAME OVER, the AI wins")
    if winner == "Player1":
        print("Victory, Player1 Wins!")


def basic_attack(past_attacks: list, board: list):
    """
    Generates a random attack for the AI, ensuring it doesn't repeat past attacks.

    Args:
    past_attacks (list): A list of previously attempted coordinates.
    board (list): The game board to attack.

    Returns:
    tuple: The (x, y) coordinates of the attack and the updated past attacks list.
    """
    command = (random.randint(0, len(board) - 1), random.randint(0, len(board) - 1))  # Random coordinate
    while command in past_attacks:  # Ensure the attack hasn't been made before
        command = (random.randint(0, len(board) - 1), random.randint(0, len(board) - 1))
    past_attacks.append(command)  # Add the attack to the list of past attacks
    return command, past_attacks  # Return the attack coordinates and updated past attacks

players = {}

if __name__ == '__main__':
    ai_opponent_game_loop()  # Start the game loop