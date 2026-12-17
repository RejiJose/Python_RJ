# link game library to main
from gamelib import *

# create game variable with window dimensions(w x h) and game title
game = Game(800,600,"Flappy Bird")

# Create background image variable
day = Image("images/day.png",game)
# resize background to game dimensions
day.resizeTo(game.width, game.height)
# set bg variable to game background
game.setBackground( day )

# game loop
while not game.over:
  game.processInput()

  # scroll background moving left at a speed of 4
  game.scrollBackground("left",4)
  
  game.update(30)
game.quit()

'''
Lesson 11 Topics:
    Adding Animations
    Setting & scrolling backgrounds
'''