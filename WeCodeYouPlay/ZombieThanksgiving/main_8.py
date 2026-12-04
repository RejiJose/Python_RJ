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
# start zombie at random location
x= randint(100,700)
y= randint(100,500)
zombie.moveTo(x,y)

#Turkey image
turkey = Image("turkey.gif", game)
turkey.resizeBy(-65)
turkey.setSpeed(3,-45)
# start turkey at random location
x= randint(100,700)
y= randint(100,500)
turkey.moveTo(x,y)

#Crosshairs image
crosshairs = Image("crosshairs.png", game)
crosshairs.resizeBy(-85)

# game status (win/lose) variables
win = Image("youwin.png",game)
lose = Image("youlose.png",game)

#sound variables
gun = Sound("Gun2.wav",0)
gobble = Sound("TurkeyGobble.wav",1)
die = Sound("ZombieDie.wav",2)

#game loop
while not game.over:
    game.processInput() #processes input from mouse, keyboard, etc.

    bk.draw() #draws the screen background
    zombie.move(True) #move includes draw. 'True' makes image bounce
    turkey.move(True)
    
    crosshairs.moveTo(mouse.x, mouse.y) #follows mouse coordinates

    # play gun sound if mouse is clicked
    if mouse.LeftClick:
      gun.play()
      
    #move turkey upon collision with zombie
    if( zombie.collidedWith(turkey) ):
        turkey.health -= 10
        turkey.moveTo( randint(100,700), randint(100,500) )
        # play gobble sound
        gobble.play()
    #move zombie upon collision with mouse(crosshairs) and left click of mouse
    if( mouse.collidedWith(zombie) and mouse.LeftClick):
        zombie.damage += 10
        zombie.speed += 2
        zombie.moveTo( randint(100,700), randint(100,500) )
        # play die sound
        die.play()

    # if turkey health is negative, end game & draw lose image
    if turkey.health <= 0:
        game.over = True
        lose.draw()

    # if zombie damage reaches/exceeds 100, end game & draw win image
    if zombie.damage >= 100:
        game.over = True
        win.draw()


    game.drawText( "Zombie Damage: " + str(zombie.damage), 10, 10)
    game.drawText( "Turkey Health: " + str(turkey.health), 250, 10)
    
    game.update(30) #refreshes the game screen periodically (fps= frames per sec)

# pause the game until user presses 'q' key
game.wait(K_q)

game.quit() #exits the game
