from json import dump
from flask import render_template, request, Flask
from game_engine import attack
from components import initialise_board, create_battleships, place_battleships
from mp_game_engine import generate_attack
from AIplayer import AIPlayer

class WebGame:
    def __init__(self, size, Placement='complex'):
        """
        Initializes the WebGame class with the board size, placement type, and AI player.
        
        Args:
        size (int): The size of the board (default is 10).
        Placement (str): The type of ship placement ('complex', 'random', etc.).
        """
        # Initialize the AI player and board size
        self.aiplayer = AIPlayer(size)
        self.size = size
        
        # Create ships and initialize other attributes
        self.ships = create_battleships()
        self.players = None
        self.Placement = Placement
        self.winner = None

    def newgame(self):
        """
        Starts a new game by initializing player data, board, ships, and AI.
        """
        # Set up player and AI data, including ship placements and player types
        self.players = {'Player': [place_battleships(initialise_board(self.size), self.ships, Placement='custom'),create_battleships(),[],'human'],'AI': [place_battleships(initialise_board(self.size), self.ships, Placement='random'),create_battleships(),[],'random']}
        # Reset AI player and winner
        self.aiplayer = AIPlayer(self.size)
        self.winner = None

    def process_attack(self, raw_data):
        """
        Processes the player's attack and the AI's response.
        
        Args:
        raw_data (Request): The HTTP request containing the attack coordinates.
        
        Returns:
        dict: A response containing the results of the attack, AI's response, and game status.
        """
        data = raw_data.args
        coords = (int(data.get('x')), int(data.get('y')))
        response = {}

        # Check if the player has already attacked this coordinate
        if coords in self.players['Player'][2]:
            return None
        
        # Player attacks AI and updates the game state
        response['hit'] = self.shoot(coords, 'Player', 'AI')
        
        # AI takes a shot
        ai_coords = self.get_ai_shot('AI')
        response['AI_Turn'] = ai_coords
        
        # AI attack result and update
        ai_hit = self.shoot(ai_coords, 'AI', 'Player')
        self.aiplayer.proccessattack(ai_coords[0], ai_coords[1], 1 if ai_hit else -1)

        # Check if the game has a winner
        self.winner = self.check_winner()
        if self.winner:
            response['finished'] = f"{self.winner} Wins!"

        return response

    def shoot(self, coords, player, target):
        """
        Executes an attack on the target and updates the player and target's board.
        
        Args:
        coords (tuple): The coordinates to attack.
        player (str): The attacking player ('Player' or 'AI').
        target (str): The target player ('Player' or 'AI').
        
        Returns:
        bool: True if the attack hits, False otherwise.
        """
        # Perform the attack and update the target's ship data
        message, self.players[target][1] = attack(coords, self.players[target][0], self.players[target][1])
        
        # Record the attack for the player
        self.players[player][2].append(coords)
        
        # If the attack is not a miss, it's a hit
        answer = (message != 'Miss!')
        return answer

    def get_ai_shot(self, player):
        """
        Determines the AI's next move based on its placement strategy.
        
        Args:
        player (str): The player whose turn it is ('AI').
        
        Returns:
        tuple: The coordinates where the AI will attack.
        """
        if self.Placement == 'simple':
            # Use the simple attack generation method
            attack = generate_attack(self.players[player][0], past_attacks=self.players[player][2], Placement='simple')[0]
        else:
            # Use the AI's custom attack method
            attack = self.aiplayer.attack()
        return attack

    def check_winner(self):
        """
        Checks if there is a winner by determining if all ships of one player have been sunk.
        
        Returns:
        str: The name of the winning player ('Player' or 'AI') or None if no winner.
        """
        for player_name, player_data in self.players.items():
            if not any(player_data[1].values()):  # If no ships remain for a player
                return next(player for player in self.players if player != player_name)
        return None

def process_placement(raw_data):
    """
    Processes the ship placement data received from the client and saves it in a JSON file.
    
    Args:
    raw_data (Request): The raw data from the client's placement request.
    
    Returns:
    dict: An empty dictionary.
    """
    # Save the placement data to a JSON file
    with open('placement.json', 'w') as data:
        dump(raw_data.json, data)
    return {}

# Initialize the game and Flask app
GAME = WebGame(10)
app = Flask(__name__)

@app.route('/placement')
def placement_interface():
    """
    Renders the ship placement interface for the player.
    
    Returns:
    Template: The HTML template for ship placement.
    """
    return render_template('shipPlacement.html', board_size=GAME.size, ships=GAME.ships)

@app.route('/', methods=['POST', 'GET'])
def root():
    """
    Initializes a new game and renders the main game interface for the player.
    
    Returns:
    Template: The HTML template for the main game interface.
    """
    GAME.newgame()
    return render_template('main.html', player_board=GAME.players['Player'][0])

@app.route('/<request_id>', methods=['POST', 'GET'])
def process(request_id):
    """
    Processes different game requests such as attack and placement.
    
    Args:
    request_id (str): The type of request ('attack' or 'placement').
    
    Returns:
    dict: A dictionary containing the response based on the request type.
    """
    # Route to either process the attack or placement depending on the request ID
    return {'attack': GAME.process_attack, 'placement': process_placement}[request_id](request)

if __name__ == "__main__":
    # Run the Flask app
    app.run()