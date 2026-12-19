from vex import *

# set up brain, drive motors, and optical sensor
brain = Brain()
left_motor = Motor(Ports.PORT1, False)
right_motor = Motor(Ports.PORT2, True)
optical_20 = Optical(Ports.PORT20)

optical_20.set_light(LedStateType.ON)

# tweak this if the car turns too much or too little
TURN_DEGREES = 90

while True:
    if optical_20.is_near_object():
        # green -> turn right, wait, then back to center
        if optical_20.color() == Color.GREEN:
            left_motor.spin_for(FORWARD, TURN_DEGREES, DEGREES, wait=False)
            right_motor.spin_for(REVERSE, TURN_DEGREES, DEGREES)
            wait(0.5, SECONDS)
            left_motor.spin_for(REVERSE, TURN_DEGREES, DEGREES, wait=False)
            right_motor.spin_for(FORWARD, TURN_DEGREES, DEGREES)
            wait(1, SECONDS)

        # red -> turn left, wait, then back to center
        elif optical_20.color() == Color.RED:
            left_motor.spin_for(REVERSE, TURN_DEGREES, DEGREES, wait=False)
            right_motor.spin_for(FORWARD, TURN_DEGREES, DEGREES)
            wait(0.5, SECONDS)
            left_motor.spin_for(FORWARD, TURN_DEGREES, DEGREES, wait=False)
            right_motor.spin_for(REVERSE, TURN_DEGREES, DEGREES)
            wait(1, SECONDS)

    wait(0.1, SECONDS)
