import random
from json import load

def initialise_board(size=10):
    """
    Initializes a game board of the specified size.

    Args:
    size (int): The size of the board (default is 10x10).

    Returns:
    list: A 2D list representing the board, initialized with None values.
    """
    board = [[None for i in range(size)] for j in range(size)]
    return board


def create_battleships(filename="battleships.txt"):
    """
    Creates a dictionary of battleships by reading from a file.

    Args:
    filename (str): The path to the file containing ship data (default is 'battleships.txt').

    Returns:
    dict: A dictionary where keys are ship names and values are their lengths.
    """
    ship_data = []
    with open(filename, "r") as file:
        for line in file:
            data = line.strip()  # Remove newline and whitespace
            data = data.split(":")  # Split ship name and length
            ship_data.append(data)
    
    battleships = {}
    for i in ship_data:
        battleships[i[0]] = int(i[1])  # Convert ship length to integer
    return battleships


def place_battleships(board, ships, Placement='simple'):
    """
    Places battleships on the board based on the chosen placement strategy.

    Args:
    board (list): The game board where ships will be placed.
    ships (dict): A dictionary containing ship names and their sizes.
    Placement (str): The placement strategy ('custom', 'simple', or 'random').

    Returns:
    list: The board with ships placed on it.
    """
    options = {'custom': custom_placement, 'simple': simple_placement, 'random': random_placement}
    return options[Placement](board, ships)


def simple_placement(board, ships):
    """
    Places ships on the board in a simple row-by-row manner.

    Args:
    board (list): The game board where ships will be placed.
    ships (dict): A dictionary containing ship names and their sizes.

    Returns:
    list: The board with ships placed in a simple pattern.
    """
    row = 0
    for ship in ships:
        for i in range(ships[ship]):  # Place each ship on the board
            board[row][i] = ship
        row += 1  # Move to the next row for the next ship
    return board


def random_placement(board, ships):
    """
    Places ships randomly on the board, ensuring they fit within the boundaries.

    Args:
    board (list): The game board where ships will be placed.
    ships (dict): A dictionary containing ship names and their sizes.

    Returns:
    list: The board with ships placed randomly.
    """
    for ship in ships:
        valid_directions = []  # List to store valid directions for placement

        # Try until a valid placement is found
        while len(valid_directions) == 0:
            position = (random.randint(0, len(board) - 1), random.randint(0, len(board) - 1))
            
            # Check if ship can be placed horizontally ('Right')
            if position[0] + ships[ship] <= len(board) - 1:
                if {board[position[1]][i] for i in range(position[0], position[0] + ships[ship])} == {None}:
                    valid_directions.append('Right')
            
            # Check if ship can be placed vertically ('Up')
            if position[1] + ships[ship] <= len(board) - 1:
                if {board[i][position[0]] for i in range(position[1], position[1] + ships[ship])} == {None}:
                    valid_directions.append('Up')

        # Randomly choose a valid direction
        if len(valid_directions) > 1:
            valid_directions.pop(random.randint(0, 1))  # Randomly choose one direction

        # Place the ship on the board based on the chosen direction
        if valid_directions[0] == 'Right':
            for i in range(position[0], position[0] + ships[ship]):
                board[position[1]][i] = ship
        else:  # 'Up' direction
            for i in range(position[1], position[1] + ships[ship]):
                board[i][position[0]] = ship
    return board


def custom_placement(board, ships):
    """
    Places ships on the board based on custom placement data from a JSON file.

    Args:
    board (list): The game board where ships will be placed.
    ships (dict): A dictionary containing ship names and their sizes.

    Returns:
    list: The board with ships placed based on custom data.
    """
    with open('placement.json', 'r') as file_data:
        data = load(file_data)  # Load the custom placement data from JSON
    
    for ship in data:
        # Check the placement orientation (horizontal or vertical)
        if data[ship][2] == 'h':  # Horizontal placement
            for i in range(int(data[ship][0]), int(data[ship][0]) + ships[ship]):
                board[int(data[ship][1])][i] = ship
        else:  # Vertical placement
            for i in range(int(data[ship][1]), int(data[ship][1]) + ships[ship]):
                board[i][int(data[ship][0])] = ship
    return board