# link game library to main
from gamelib import *

# create game variable with window dimensions(w x h) and game title
game = Game(800,600,"Flappy Bird")

# Create background image, resize it and set as background
day = Image("images/day.png",game)
day.resizeTo(game.width, game.height)
game.setBackground( day )

# create bird animation
bird = Animation("images/bird.png", 3, game, 132/3, 34, 4)

# create bar animation, resize and position object
bar = Animation("images/bar.png", 3, game, 700, 110, 3)
bar.resizeTo(game.width, 110)
bar.y = game.height - 50

# create rings animation and position object
rings = Animation("images/ring2.png", 64, game, 512/8, 512/8 )
rings.x = 500

# game loop
while not game.over:
  game.processInput()

  # scroll background moving left at a speed of 4
  game.scrollBackground("left",4)
  
  # draw animations for bird, bar, ring
  bird.draw()
  bar.draw()
  rings.draw()

  game.update(30)
game.quit()
