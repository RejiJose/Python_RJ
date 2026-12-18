# link game library to main
from gamelib import *

# create game variable with window dimensions(w x h) and game title
game = Game(800,600,"Flappy Bird")

# Create background image, resize it and set as background
day = Image("images/day.png",game)
day.resizeTo(game.width, game.height)
game.setBackground( day )

# create bird animation

# create bar animation, resize and position object

# create rings animation and position object

# game loop
while not game.over:
  game.processInput()

  # scroll background moving left at a speed of 4
  game.scrollBackground("left",4)
  
  # draw animations for bird, bar, ring


  game.update(30)
game.quit()

'''
Lesson 11 Topics:
    Adding Animations: changing parameters & frame rate(speed)
    Positioning objects on screen
'''