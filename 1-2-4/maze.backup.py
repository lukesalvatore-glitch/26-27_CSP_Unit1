import turtle as trtl
import random as rand

# Setup Turtles
painter = trtl.Turtle()
painter.left(90)
painter.pensize(5)
painter.speed(0)

# Defaults
num_walls = 25
wall_length = 15
increment = 15

# Functions
def draw_door(distance):
    painter.forward(distance)
    painter.penup()
    painter.forward(increment * 2)
    painter.pendown()

def draw_barrier(distance):
    painter.forward(distance)
    painter.left(90)
    painter.forward(increment * 2)
    painter.backward(increment * 2)
    painter.right(90)

for steps in range(num_walls):
    # increment wall-length
    wall_length += increment

    if steps > 4:
        # Randomize start of the door
        door_start = rand.randint(increment * 2,(wall_length - increment * 2))
        barrier_start = rand.randint(increment * 2, (wall_length - increment * 2))

        # Keep regenerating until they are not equal
        # while (door_start == barrier_start)
        while(abs(door_start - barrier_start) < (increment * 2)):
            door_start = rand.randint(increment * 2, (wall_length - increment * 2))
            barrier_start = rand.randint(increment * 2, (wall_length - increment * 2))

        # If the door is first
        if door_start < barrier_start:
            # Draw the door
            draw_door(door_start)

            # Draw the Barrier
            draw_barrier(barrier_start - door_start - (increment * 2))

            # Draw the rest of the wall
            painter.forward(wall_length - barrier_start)

        # Barrier comes first
        else:
            # Draw the barrier
            draw_barrier(barrier_start)

            # Draw the door
            draw_door(door_start - barrier_start)

            # Draw rest of the wall
            painter.forward(wall_length - door_start - increment * 2)

    else:
        painter.forward(wall_length)

    # Turn painter left for next wall
    painter.left(90)

painter.hideturtle()

wn = trtl.Screen()
wn.mainloop()

