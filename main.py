#🧩 Hardle 1

def turn_right():
    turn_left()
    turn_left()
    turn_left()

def moving():
    move()
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()

for x in range(6):
    moving()


#---

#🧩 Hardle 2

def turn_right():
    turn_left()
    turn_left()
    turn_left()

def moving():
    move()
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()

while not at_goal():
    moving()


#---

#🧩 Hardle 3

def turn_right():
    turn_left()
    turn_left()
    turn_left()

def moving():
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()

while not at_goal():
    if not front_is_clear():
        moving()
    else:
        move()


#---

🧩 Hardle 4

def turn_right():
    turn_left()
    turn_left()
    turn_left()

def movements():
    turn_left()
    while wall_on_right():
        move()
    turn_right()
    move()
    turn_right()
    move()
    while front_is_clear():
        move()
    turn_left()

while not at_goal():
    if front_is_clear():
        move()
    else:
        movements()