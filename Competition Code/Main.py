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
MAX_RPM = 200.0

# The Max speed That the robot can handle
MAX_SPEED = 90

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
    go_straight(23.496, 90)
    turn(90)
    line_follow_distance(87.425)
    turn(86.30)
    go_straight(110.022, 90)
    turn(41.3)
    line_follow_distance(dist_1)
    turn(-90)
    score_puck(80, 90)
    turn(180)
    see_line(40)
    turn(-90)
    line_follow_distance(dist_2)
    turn(180)
    line_follow_distance(30.48)
    turn(90)
    score_puck(80, 90)
    turn(180)
    go_straight(172.72, 90)
    score_puck(50)


# STOP ALL FUNCTION
@event.is_press('b')
def stop():
    cyberpi.led.off()
    mbot2.EM_stop("all")
    cyberpi.stop_all()

def go_straight(distance, rpm):
    circumference = math.pi * D_W
    t = (60* distance)/ (rpm * circumference)

    # acceleration
    while rpm < MAX_SPEED:
        mbot2.EM_set_speed(rpm, "EM1")
        mbot2.EM_set_speed(-rpm, "EM2")
        speed *= 1.25
        time.sleep(0.05) 

    mbot2.EM_set_speed(rpm, "EM1")
    mbot2.EM_set_speed(-rpm, "EM2")
    time.sleep(t)

    # Stop the motors when exiting the loop
    mbot2.EM_stop("all")

def turn(angle):
    rpm = 50
    t = (WHEELBASE * abs(angle)) / (6 * rpm * D_W)
    speed = rpm if angle > 0  else -rpm

    mbot2.EM_set_speed(speed, "EM1")
    mbot2.EM_set_speed(speed, "EM2")
    time.sleep(t)

    # Stop the motors when exiting the loop
    mbot2.EM_stop("all")

def line_follow_distance(distance):
    # Set the target distance of the robot to degrees of of turning the wheels
    target_degrees = (distance/WHEEL_CIRC) * 360
    mbot2.EM_reset_angle("all")

    # Variables and Tuning parameters
    target_power = 90.0  #Default speed when on a 'true' straight line
    start_power = 30.0 # starting slow speed
    ramp_time = 0.5 # amount of time to get to full speed

    kp = 95.0 # proportional gain
    ki = 1.0 # integral gain
    kd = 2.6 # derivative gain

    accumulated_integral = 0.0
    previous_error = None # changed from 0 to prevent massive derivative spikes
    last_seen_side = 1 # A value to rember if the line was seen to the left or the right via 

    start_time = cyberpi.timer.get() # adding the absolute time that the loop started at.
    last_time = start_time
    # Main Line following loop
    while True:
        # Checking if what angle both of the motors are at
        left_deg = mbot2.EM_get_angle("EM1")
        right_deg = mbot2.EM_get_angle("EM2")
        traveled_deg = (left_deg - right_deg) / 2.0

        # Exiting the while loop when the correct degrees is traveled. 
        if traveled_deg >= target_degrees:
            break

        # This is to get the sensor reading from the line. 
        line_state = mbuild.quad_rgb_sensor.get_line_sta("all", 1)

        # Get th current time from the cyber pi. 
        current_time = cyberpi.timer.get()
        # Set the dt variable of the pid loop to the difference between the current time and last know time. 
        dt = current_time - last_time
        # Set the dt variable to 1ms if the time variable is less or equal to zero
        if dt <= 0:
            dt = 0.001
        last_time = current_time

        # Smoothly ramping from start power to target power
        ramp_ratio = min(1.0, (current_time - start_time)/ramp_time)
        base_power = start_power + (target_power - start_power) * ramp_ratio

        # Massive bang bang if the sensors loses the line by looking at the last know position
        if line_state == 0 or str(line_state) in ("0", "0000"):
            accumulated_integral = 0.0
            line_error = 1.0 * last_seen_side
            error_rate = 0.0
        # Main Error calculation
        else:
            # Scaling down the error by 100 
            line_error = mbuild.quad_rgb_sensor.get_offset_track(1) / 100.0
            # This adds the accumulated error over time; 
            # min and max functions prevent the number from growing infinitely large
            accumulated_integral = max(-1.0, min(1.0, accumulated_integral + line_error * dt))
            # Updates the last known position of the line.
            if line_error > 0.05:
                last_seen_side = 1
            elif line_error < -0.05:
                last_seen_side = -1
            # Calculate how fast the Error is changing over time. 
            # error_rate = (line_error - previous_error) / dt
            if previous_error == None:
                error_rate = 0
            else:
                error_rate = (line_error - previous_error) / dt

        previous_error = line_error
        # This is the calculation of the PID 
        # P = kp * line_error
        # I = ki * accumulated_integral
        # D = kd * error_rate

        # Scale the steering to the ramp speed so it does not slamm 100% power off the gate
        scale = base_power / target_power
        steering_correction = scale * ((kp * line_error) + (ki * accumulated_integral) + (kd * error_rate))
        # This sets the steering speed bounds 
        total_steering_correction = max(-200.0, min(200.0, steering_correction))

        # Applying the error to the speed of the motors
        left_motor_power = base_power - total_steering_correction
        right_motor_power = -(base_power + total_steering_correction)
        mbot2.drive_power(left_motor_power, right_motor_power)

    # Stop the motors when exiting the loop
    mbot2.EM_stop("all")

def hard_brake(forward_dist):
    go_straight(forward_dist, 125)
    speed = 125
    # Deacceleration
    while speed > 5:
        mbot2.EM_set_speed(speed, "EM1")
        mbot2.EM_set_speed(-speed, "EM2")
        speed *= 0.85
        time.sleep(0.05) 

    mbot2.EM_set_speed(0, "EM1")
    mbot2.EM_set_speed(0, "EM2")

def see_line(rpm):
    # find out the current state of the rgb sensor
    
    state = mbuild.quad_rgb_sensor.get_line_sta(1)
    
    # check if all four quad RGB probes see a black line
    # if not set them to a speed.
    if state == 0:
        mbot2.EM_stop("all")
    else: 
        mbot2.EM_set_speed(rpm, "EM1")
        mbot2.EM_set_speed(-rpm, "EM2")

def score_puck(speed, motor_deg):
# JUST DRIVE STRAIGHT FOR THIS NOT ALOT ACTUALLY NEEDS TO HAPPEN
    
    deg_per_sec = 331.797 #calcualted from video

    # checking which direction to spin
    if motor_deg < 0:
        speed = -speed

    # how long to wait until motor stops
    run_t = abs(motor_deg) / deg_per_sec

    mbot2.EM_set_speed(50, "EM1")
    mbot2.EM_set_speed(-50, "EM2")
    while True:
        distance = mbuild.ultrasonic2.get(1)
        if 0 < distance <= DIST_FROM_GOAL:
            break
        time.sleep(0.02)

    mbot2.EM_stop("all")
    mbot2.motor_set(speed, "M1")
    time.sleep(run_t)
    mbot2.motor_set(-speed, "M1")
    time.sleep(run_t)
    mbot2.motor_set(0, "M1")