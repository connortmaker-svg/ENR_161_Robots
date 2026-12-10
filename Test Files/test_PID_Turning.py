import time 
import event
import cyberpi
import mbot2
import mbuild
import math

# MBOT2 CONSTANTS
D_W = 6.45
WHEELBASE = 11.95
WHEEL_CIRC = D_W * math.pi
MAX_RPM = 60

# The Max speed That the robot can handle
MAX_SPEED = 45

DIST_FROM_GOAL = 40 # Currently a guess
DIST_TO_GOAL = 20 # also a guess

# Distance from edge of center circle to line follow = 23.495
# Distance from Center point on board to Center of puck along line is 5.985 + 78.74cm
# Distance from puck to centerline is 5.985 + 30.48cm
dist_1 = 78.74 + 5.985 + 5.985 + 30.48
dist_2 = 30.48 + 5.985 + 5.985 + 157.48 + 5.985 + 5.985 + 60.96 + 5.985

@event.start
def setup():
    cyberpi.display.show_label("A = GO", 16, 0, 0, 0)
    cyberpi.display.show_label("B = STOP", 16, 0, 20, 1)

@event.is_press('a')
def main():
    
    time.sleep(1.00)
    # Start the Run herel
    turn(90)

def turn(target_angle):
    # Variables and Tuning parameters
    kp = 1.2 # proportional gain
    kd = 0.08 # derivative gain
    ki = 0.1 # integral gain

    tolerance = 0.35 # how close in degrees the robot needs to be to stop
    timeout = 4.0 # max time the loop can run before stopping

    # Reset the gyro so the turn starts from 0
    cyberpi.reset_yaw()

    accumulated_integral = 0.0
    previous_error = target_angle
    start_time = time.time() # adding the absolute time that the loop started at
    previous_time = start_time

    settled_count = 0 # counts how many times in a row the robot is on target

    # Main turning loop
    while (time.time() - start_time) < timeout:
        # Get the current time
        now = time.time()
        # Set the dt variable of the pid loop to the difference between the current time and last known time
        dt = now - previous_time
        # Set the dt variable to 10ms if the time variable is less or equal to zero
        if dt <= 0:
            dt = 0.01
        previous_time = now

        # This is to get the current angle from the gyro (negated to match motor direction)
        current_angle = -cyberpi.get_yaw()
        # Main Error calculation, wrapped so it stays between -180 and 180
        error = (target_angle - current_angle + 180) % 360 - 180    

        # Exiting the while loop when the robot stays within tolerance for 5 checks in a row
        if abs(error) <= tolerance:
            settled_count += 1
            if settled_count >= 5:
                break
        else:
            settled_count = 0

        # This adds the accumulated error over time;
        # min and max functions prevent the number from growing infinitely large
        accumulated_integral += error * dt
        accumulated_integral = max(-30, min(30, accumulated_integral))

        # Calculate how fast the Error is changing over time
        derivative = (error - previous_error) / dt
        previous_error = error

        # This is the calculation of the PID
        # P = kp * error
        # I = ki * accumulated_integral
        # D = kd * derivative
        full_error = (kp * error) + (ki * accumulated_integral) + (kd * derivative)

        # This sets the turning speed bounds
        speed = max(-MAX_RPM, min(MAX_RPM, full_error))

        # Applying the error to the speed of the motors
        mbot2.EM_set_speed(speed, "EM1")
        mbot2.EM_set_speed(speed, "EM2")

        time.sleep(0.01)

    # Stop the motors when exiting the loop
    mbot2.EM_stop("all")