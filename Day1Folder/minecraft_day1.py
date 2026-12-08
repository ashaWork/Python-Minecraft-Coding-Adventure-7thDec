# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
################# Function Section #############################


################## On Chat Commands Section #####################
def Teleport():
    agent.teleport_to_player()

player.on_chat("come", Teleport)

def Forward():
    agent.move(FORWARD,1)

player.on_chat("fw",Forward)

def Backward():
    agent.move(BACK,1)

player.on_chat("bk",Backward)

def Up():
    agent.move(UP,1)

player.on_chat("up",Up)

def down():
    agent.move(DOWN,1)
player.on_chat("down", down)

def turn_left():
    agent.turn(LEFT)
player.on_chat("tl", turn_left)

def turn_right():
    agent.turn(RIGHT)
player.on_chat("tr", turn_right)


def Moving_Steps():
    agent.move(FORWARD,4)
    agent.move(LEFT,4)
    agent.move(FORWARD,3)
    agent.move(UP,1)
    agent.move(FORWARD,1)
    agent.move(UP,1)
    agent.move(FORWARD,1)
    agent.move(UP,1)
    agent.move(FORWARD,1)
    

player.on_chat("ob1", Moving_Steps)