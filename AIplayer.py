import numpy
from components import initialise_board, create_battleships

class AIPlayer:
    def __init__(self, size = 10):
        """
        Initializes the AI player with a given board size and default values for attributes.
        
        Args:
        size (int): The size of the board (default is 10).
        """
        # Initialize the board and set the board size
        self.board = initialise_board(size)
        self.size = size
        
        # Initialize probability grid to keep track of attack likelihoods
        self.probability = [[0 for i in range(0, size)] for j in range(0, size)]
        
        # Initialize ships using the helper function create_battleships
        self.ships = create_battleships()
        
        # Valid moves and update options for placing ships
        self.validmove = {'vertical': self.checkvertical, 'horizontal': self.checkhorizontal}
        self.updateoptions = {'vertical': self.placevertical, 'horizontal': self.placehorizontal}
        
        # AI mode: 'search' for ships, 'destroy' when targeting a ship
        self.mode = ['search', (-1, -1)]

    def getbest(self):
        """
        Finds the best possible move for the AI based on the probability grid.
        
        Returns:
        Tuple: The coordinates of the best move and its score.
        """
        bestscore = -1
        bestmove = (-1, -1)
        
        # Iterate over the probability grid to find the best move
        for i, row in enumerate(self.probability):
            for j, value in enumerate(row):
                if (value > bestscore) and (self.mode_check(i, j) and self.board[i][j] is None):
                    bestmove = (i, j)
                    bestscore = value
        return bestmove, bestscore

    def proccessattack(self, y_coords, x_coords, success):
        """
        Updates the board after the AI makes an attack and processes the result.
        
        Args:
        y_coords (int): The y-coordinate of the attack.
        x_coords (int): The x-coordinate of the attack.
        success (int): The result of the attack, 1 for success, 0 for failure.
        """
        # Update the board with the attack result
        self.board[y_coords][x_coords] = success
        
        # If the attack was successful and the AI is in search mode, switch to destroy mode
        if self.mode[0] == 'search' and success == 1:
            self.mode[0] = 'destroy'
            self.mode[1] = (y_coords, x_coords)

    def get_positions(self, ship):
        """
        Determines valid positions for a given ship and updates the probability grid.
        
        Args:
        ship (int): The size of the ship.
        """
        for i, row in enumerate(self.board):
            for j in range(len(row)):
                for direction in ['vertical', 'horizontal']:
                    if self.validmove[direction](i, j, ship):
                        self.updateoptions[direction](i, j, ship)

    def generateoptions(self):
        """
        Generates possible attack options based on available ships and updates the probability grid.
        
        Returns:
        List: The updated probability grid for possible attack options.
        """
        for _, length in self.ships.items():
            self.get_positions(length)
        return self.probability

    def checkvertical(self, y_coords, x_coords, ship):
        """
        Checks if a ship can be placed vertically starting from a specific coordinate.
        
        Args:
        x_coords (int): The starting x-coordinate.
        y_coords (int): The starting y-coordinate.
        ship (int): The size of the ship.
        
        Returns:
        bool: True if the ship can be placed vertically, False otherwise.
        """
        if self.mode[0] == 'destroy':
            # Ensure the ship is placed around the previously hit spot if in 'destroy' mode
            if not (self.mode[1][0] in range(y_coords,y_coords + ship) and self.mode[1][1] == x_coords):
                return False
                
        # Check if the ship placement would exceed the board size
        if y_coords + ship > self.size:
            return False
        
        # Check if there is any existing ship or invalid spot in the vertical range
        if -1 in {self.board[i][x_coords] for i in range(y_coords, y_coords + ship)}:
            return False
        return True

    def checkhorizontal(self, y_coords, x_coords, ship):
        """
        Checks if a ship can be placed horizontally starting from a specific coordinate.
        
        Args:
        y_coords (int): The starting y-coordinate.
        x_coords (int): The starting x-coordinate.
        ship (int): The size of the ship.
        
        Returns:
        bool: True if the ship can be placed horizontally, False otherwise.
        """
        if self.mode[0] == 'destroy':
            # Ensure the ship is placed around the previously hit spot if in 'destroy' mode
            if not (self.mode[1][1] in range(x_coords,x_coords + ship) and self.mode[1][0] == y_coords):
                return False
                
        # Check if the ship placement would exceed the board size
        if x_coords + ship > self.size:
            return False
        
        # Check if there is any existing ship or invalid spot in the horizontal range
        if -1 in {self.board[y_coords][i] for i in range(x_coords, x_coords + ship)}:
            return False
        return True

    def placevertical(self, y_coords, x_coords, ship):
        """
        Updates the probability grid when a ship is placed vertically.
        
        Args:
        y_coords (int): The starting y-coordinate.
        x_coords (int): The starting x-coordinate.
        ship (int): The size of the ship.
        """
        for i in range(y_coords, y_coords + ship):
            self.probability[i][x_coords] += 1

    def placehorizontal(self, y_coords, x_coords, ship):
        """
        Updates the probability grid when a ship is placed horizontally.
        
        Args:
        y_coords (int): The starting y-coordinate.
        x_coords (int): The starting x-coordinate.
        ship (int): The size of the ship.
        """
        for i in range(x_coords, x_coords + ship):
            self.probability[y_coords][i] += 1

    def attack(self):
        """
        Simulates an attack by the AI, determining the best move and resetting the probability grid after each attack.
        
        Returns:
        Tuple: The coordinates of the best attack move.
        """
        self.generateoptions()
        bestmove, bestscore = self.getbest()
        
        # If no good move is found, reset to 'search' mode and try again
        if bestscore == 0:
            self.mode[0] = 'search'
            self.generateoptions()
            bestmove, bestscore = self.getbest()
        
        # Reset the probability grid after attacking
        self.probability = [[0 for i in range(0, self.size)] for j in range(0, self.size)]
        
        return bestmove

    def mode_check(self, y_coords, x_coords):
        """
        Checks if a move is valid based on the current AI mode ('search' or 'destroy').
        
        Args:
        y_coords (int): The y-coordinate to check.
        x_coords (int): The x-coordinate to check.
        
        Returns:
        bool: True if the move is valid in the current mode, False otherwise.
        """
        if self.mode[0] == 'destroy':
            return True
        
        # If all possible coordinates are filled with values, return True
        if not None in set(numpy.array(self.board).flatten()[::2]):
            return True
        
        # Return True if the sum of coordinates is even (an arbitrary condition)
        return (x_coords + y_coords) % 2 == 0