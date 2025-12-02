# Ben Hoskins ECM1400 Coursework - Battleships

#Prerequisities
1. Python 3.12 installed on your system
2. Python Libraries: "flask", "numpy", "pytest"
3. Access to a web browser
4. Access to the folders 'tests' and 'templates'
5. Access to the text file 'battleships.txt'
6. Access to the json file 'placement.json'

#Installations
1. Open your command prompt and run the command 'pip install flask'
2. Open your command prompt and run the command 'pip install numpy'
3. Open your command prompt and run the command 'pip install pytest'

#Testing
Move the '.py' file into the main directory and run the pytests that are provided

#Usage
- The simple_game_loop mode can be run either by running 'game_engine.py' directly.

- The ai_opponent_game_loop mode can be run by running 'mp_game_engine.py' directly.

- For the Web-interface using 'flask':
1. Run 'main.py'
2. To place your battleships go to http://127.0.0.1:5000/placement
3. After finishing placing your battleships, click 'send board'
4. You will then be taken to the main game interface
5. Attack the AI's battleships by clicking anywhere on its board
6. Once all the ships have been destroyed and the game is over the website will produce an alert at the top of the screen.

#Self-assessment:
1. The 'components.py' module is completed to meet the criteria outlined and each function performs as expected.
2. The 'game_engine.py' module fulfils all the criteria outlined and when run performs as expected and also deals with unexpected inputs.
3. The 'main.py' module fulfils the criteria outlined by using object-oriented programming to avoid globalising too many variables and it
allows the program to easy access the data required. When runnig the module, the flask website runs with an error popping up regarding 'favicon.ico',
but this doesnt affect the functionality of the module.
4. In order to further the complexity of the game, i designed the 'AIplayer.py' module which is a more advanced model making use of probabilities to determine
the most likely position of the next part of the ship as well as my own strategy of shooting in diagonals to limit the possible positions of ships by taking into
consideration their size, this creates a bot which can beat most players.

#License
MIT License
Copyright (c) 2023 Ahnaf Tahmid Haque

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.