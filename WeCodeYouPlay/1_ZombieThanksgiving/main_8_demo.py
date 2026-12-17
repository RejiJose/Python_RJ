from gamelib import *

#create game variable with dimensions(w x h) and title
game = Game(800, 600, "Zombie Thanksgiving")

#Background image
bk = Image("Zbk.jpg", game) #create variable for background image
bk.resizeTo(800, 600) #resize image to given width x height

#Zombie image
zombie = Image("zombie.png", game)#create variable for zombie image
zombie.resizeBy(-90) #reduce/enlarge image by percentage
zombie.setSpeed(2,60) #set movement speed and angle
zombie.moveTo( randint(100,700), randint(100,500) )  #start zombie at random location

#Turkey image
turkey = Image("turkey.gif", game)
turkey.resizeBy(-65)
turkey.setSpeed(3,-45)
turkey.moveTo( randint(100,700), randint(100,500) )  #start turkey at random location

#Crosshairs image
crosshairs = Image("crosshairs.png", game)
crosshairs.resizeBy(-85)

# game status (win/lose) variables


#game loop
while not game.over:
    game.processInput() #processes input from mouse, keyboard, etc.

    bk.draw() #draws the screen background
    zombie.move(True) #move() includes draw. 'True' makes image bounce
    turkey.move(True)
    
    crosshairs.moveTo(mouse.x, mouse.y) #follows mouse coordinates
      
    #move turkey upon collision with zombie; drop health
    if( zombie.collidedWith(turkey) ):
        turkey.health -= 10
        turkey.moveTo( randint(100,700), randint(100,500) )

    #move zombie upon collision with mouse(crosshairs) and left click of mouse; 
    #raise damage & speed
    if( mouse.collidedWith(zombie) and mouse.LeftClick):
        zombie.damage += 10
        zombie.speed += 2
        zombie.moveTo( randint(100,700), randint(100,500) )

    # if turkey health at or below zero, end game & draw lose image

    # if zombie damage at or above 100, end game & draw win image


    # display health & damage levels
    game.drawText( "Zombie Damage: " + str(zombie.damage), 10, 10)
    game.drawText( "Turkey Health: " + str(turkey.health), 250, 10)
    
    game.update(30) #refreshes the game screen periodically (fps= frames per sec)
# pause the game until user presses 'q' key

game.quit() #exits the game

'''
Lesson 8 Topics:
    Game status images: win/lose
    Exiting the game loop
    Pausing game until key pressed
'''
