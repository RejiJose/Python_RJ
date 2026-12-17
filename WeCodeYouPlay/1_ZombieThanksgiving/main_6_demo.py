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
     

    # if crosshair/mouse hits zombie and mouse is clicked, move zombie to random location


    # make crosshair follow mouse position
    crosshair.moveTo(mouse.x, mouse.y)

    # update game
    game.update(30)
    # end of game loop

# quit game
game.quit()

'''
Lesson 6 Topics:
    Decisions (if / else); Logical operators: and, or

    Event 1: Image colliding with another (zombie bites turkey)
    Action 1: If zombie collides with turkey, move turkey to random location

    Event 2: Mouse left click
    Action 2: If mouse collides with zombie AND mouse is clicked, move zombie to random location
    
'''

