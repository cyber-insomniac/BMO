from gpiozero import Button
from time import sleep

# Buttons
up = Button(0)
down = Button(0)
left = Button(0)
right = Button(0)

left_click = Button(0, bounce_time=0.05)
right_click = Button(0, bounce_time=0.05)
playful = Button(21, bounce_time=0.05)

# left and right click should only be called once
left_click.when_pressed = lambda: print("Left click")
right_click.when_pressed = lambda: print("Right click")

# playful should only be called once
def playful_action():
    print("Playful behaviour")
    # Random servo activation goes here

playful.when_pressed = playful_action

# seeing if the rest of the buttons activate
while True:
    if up.is_pressed:
        print("Move up")

    if down.is_pressed:
        print("Move down")

    if left.is_pressed:
        print("Move left")

    if right.is_pressed:
        print("Move right")
    sleep(0.01)
