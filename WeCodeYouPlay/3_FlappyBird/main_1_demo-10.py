# link game library to main
from gamelib import *

# create game variable with window dimensions(w x h) and game title
game = Game(800,600,"Flappy Bird")

# Create background image variable

# resize background to game dimensions

# set bg variable to game background

# game loop
while not game.over:
    game.processInput()

    # scroll background moving left at a speed of 4
  
    game.update(30)
game.quit()

'''
Lesson 10 Topics:
    Organizing & referencing resources like images & sound files in folders
    Setting & scrolling backgrounds
'''