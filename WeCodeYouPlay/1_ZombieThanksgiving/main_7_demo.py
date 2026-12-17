# link game library to main
from gamelib import *

# create game variable: dimensions(w x h) and title
game = Game( 800, 600, "Zombie Thanksgiving" )

# create background image & resize to canvas dimensions
bk = Image("Zbk.jpg",game)
bk.resizeTo( 800, 600 )

# create zombie image, resize(%) & set speed values
zombie = Image("zombie.png", game)
zombie.resizeBy(-85)
zombie.setSpeed(2,60)
# start zombie at random location
x = randint(  100, 700  )
y = randint(  100, 500  )
zombie.moveTo( x, y )

# create turkey image, resize(%) & set speed values
turkey = Image("turkey.gif", game)
turkey.resizeBy(-50)
turkey.setSpeed(3,-45)
# start turkey at random location
x = randint(  100, 700  )
y = randint(  100, 500  )
turkey.moveTo( x, y )

# create crosshair image, resize(%) & draw
crosshair = Image("crosshair.png", game)
crosshair.resizeBy(-85)

# game loop
while not game.over:
    # process inputs
    game.processInput()
    # draw background
    bk.draw()
    # move zombie & turkey. Ensure bounce
    zombie.move(True)
    turkey.move(True)

    # if zombie bites turkey, move turkey to random location
    if zombie.collidedWith( turkey ):
      x = randint(  100, 700  )
      y = randint(  100, 500  )
      turkey.moveTo( x, y )
      # when bit by zombie, decrease turkey's health
      turkey.health -= 5

    # if crosshair/mouse hits zombie and mouse is clicked, move zombie to random location
    if crosshair.collidedWith( zombie ) and mouse.LeftClick:
      x = randint(  100, 700  )
      y = randint(  100, 500  )
      zombie.moveTo( x, y )
      # when hit by mouse, increase zombie's damage and speed
      zombie.damage += 10
      zombie.speed += 2

    # make crosshair follow mouse position
    crosshair.moveTo(mouse.x, mouse.y)

    # display turkey's health and zombie's damage values
    #game.drawText(turkey.health, 100,20)
    game.drawText("Turkey's Health: " + str(turkey.health), 100,10)
    game.drawText("Zombie's Damage: " + str(zombie.damage), 100,30)
    
    # update game
    game.update(30)
    # end of game loop

# quit game
game.quit()

'''
Lesson 7 Topics:
  Identify health and damage variables in gamelib
  Increment damage & decrement health values
  Displaying text using game.drawText()
    
'''
