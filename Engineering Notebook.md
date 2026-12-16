# Engineering Notebook for ENR 161

This is the engineering notebook that will house all the ideas, thoughts, and planning for the ENR 161 Robotics Competition. 

**ENR 161 Team:**

| Name | Email |
| --- | --- |
| Connor Klute | cklute@student.monroecc.edu |
| Jalaluddin | Jmohammadi1@student.monroecc.edu | 

# Table of Contents

| Section | Topic |
| --- | --- |
| 1.0 | Week 1 |
| 2.0 | Week 2 |
| 3.0 | Week 3 |
| 4.0 | Week 4 |
| 5.0 | Competition |

# 1.0 | Initial Prompt

`To design and build an autonomous robot that can successfully make hockey goals with five pucks
(painted wooden dowels) laid down on a track while a goalie (3D printed panel operated by a motor)
intermittently blocks the goal. The pucks must be delivered to the appropriate opposing team goal. The
robots will have a maximum time of 150 seconds in each of the two allotted trials. The robot must begin
completely within the center circle but may expand to any size during the trial.`

| Restrictions |
| --- | 
| You must use the mBot2 |
| You must use Python as the programming language. |
| The goalies will expose the goal for ~3 seconds and obstruct the goal for ~2seconds in an endless loop |
| You are allowed to request additional Lego components on request |
| You can add your own non-Lego components as long as they total less than $15 |
| 3D printing is allowed. If you don’t have your own 3D printer, some student clubs allow some amount of free printing (e.g., Engineering Leadership Council in 03-132). |
| Scoring is defined as the appropriate color passing completely through the goal or preventing the goalie door from closing |

<!-- -This is the photo of the course taken from the Competition Rule Book- -->
![Figure 1](<Photos for Notebook/Figure 1.png>)


# 1.1 | Inital Plans (Week 1)

The intial plan that was drawn up that our team wanted to accomplish the full spectrum of the game. 

- Scoring all 5 pucks in there designated holes

- Fully utilize a PID algorithm with all three variables, as the provided code only utilized the P term

- Hoping to Complete the entire game within a 30 to 45 second time frame. 

# 1.1 | Code

The current codebase is setup as a github repository that this Markdown file exsists in. The folders show as follows:

| Folder | Item | 
| --- | --- |
| Assignments | This is where all of the different assignments and reports that go over specific items for the Robot are located |
| Competition Code | The final resting spot for all the different code that will be used in the competition |
| Test Files | This is the main working folder as I test out different ideas and execute them, the most changes in code will be here |
| Main Folder | The Engineering Notebook and Final Report will be housed | 

# 1.2 | Reflection Questions

1: How many points are you planning on scoring? What is the plan for how to robot will navigate the board and score points? What are the subtaks (smaller actionable tasks) that need to be accomplished?

Answer(s): 
- Currnently I am planning on maximum points; which breaks down to 4 points for the black puck, 12 points for the red and blue pucks, and potentionally a few addtional points.

- Currently my plan for having the robot navigate is to utilize my line following function within the repository for maximum speed between the two goals.

- The current subtasks are; line following, puck manipulation, scoring, and pathing. 

2: What subtake have you benn working on this week and how is that going?

Answer(s):
- I have been working on the line following subtask and planning the pathing. The line following has been nearly fully tuned, there is a bit of wobble in the corners, but it is still driving around the corners in the line. 

3: What are some norms that your team has agreed on (e.g., when will you meet outside of class? How will you make sure one person is not doing all the work?)

Answer(s):
- Currently We have seperated the tasks; I am focusing on the Line following and the main pathing algorithim for the robot. And my parnter is working on the puck manipulation and potential scoring.

- We are working on the two main aspects in paraell and hopefully once we come back after break we work through combining the two processes together. 

4: What are the goals for the upcoming week and what needs to be done to meet those goals?

Answer(s):
- Over the Thanksgiving break I plan to fully flush out the pathing algorithm and plan for how the game will be played. Which will just require time to be put into the project. 

# 1.3 | Personal Time Spent on Project for Week 1 

This is all the time spent on the project by myself (Connor). Inside this github repository will be everything recorded that is created for the ENR 161 Robotic section. 

| Date | Hours Spent | What was done | 
| --- | --- | --- |
| 10/28 | 2 to 3 | Created the main Line following program that will be utilized in the Competition |
| 10/29 | ~20 minutes | Edited the dt function in the line following to attempt to fix the wobble in the movement |
| 11/17 | 3 total | Attempted to create differential turning with the line following for more optimized line following, currently unsuccesful. |
| 11/17 | ~1 | Spent time tuning the PID values within the line following code to get a much smoother line out of the robot, currently semi-successful; Also created a quick inital test on throwing the black puck into the goal through brute force, that was massivly unsuccesful. |
| 11/18 | ~1 | Created the intial document of the Engineering Notebook to fully fill out later. | 
| 11/19 | ~2 | Fully flushed out the Engineering Notebook for Week 1 | 

# 2.0 | Stuff for the week

This week had coinsided with the MCC thanksgiving break, so not as much content was created this week; but an emphasis on completing the tuning for the line following and how to play the game was completed. 


# 2.1 | Code for the week done

A fully fleshed out the PID loop for line following and the robot runs extremly smooth around the course, with the correct time calculation for how long the loop must run. The following code is the fully built PID loop. 

``` Python

    def line_follow():
    # Variables and Tuning parameters
    base_power = 90.0  #Default speed when on a 'true' straight line
    kp = 95.0 # proportional gain
    ki = 0.0 # integral gain
    kd = 2.6 # derivative gain

    accumulated_integral = 0.0
    previous_error = 0.0
    last_seen_side = 1 # A value to rember if the line was seen to the left or the right via 

    last_time = 0.0
    # Main Line following loop
    while True:
        # This is to get the sensor reading from the line. 
        line_state = mbuild.quad_rgb_sensor.get_line_sta("all", 1)

        # Get th current time from the cyber pi. 
        current_time = cyberpi.timer.get()
        # Set the dt variable of the pid loop to the difference between the current time and last know time. 
        dt = current_time - last_time
        last_time = current_time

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
            error_rate = (line_error - previous_error) / dt


        previous_error = line_error
        # This is the calculation of the PID 
        # P = kp * line_error
        # I = ki * accumulated_integral
        # D = kd * error_rate
        steering_correction = (kp * line_error) + (ki * accumulated_integral) + (kd * error_rate)
        # This sets the steering speed bounds 
        total_steering_correction = max(-200.0, min(200.0, steering_correction))

        # Applying the error to the speed of the motors
        left_motor_power = base_power - total_steering_correction
        right_motor_power = -(base_power + total_steering_correction)
        mbot2.drive_power(left_motor_power, right_motor_power)
```

Also I have created a DEFAULT layout for the begining of each code file for the Mbot2. This helps in creating a more streamlined process when a new program must be written. Then inside the A and B event functions can be anynumber of different functions so that the process of adding code is optimal. 

``` python
import time 
import event
import cyberpi
import mbot2
import mbuild

@event.start
def setup():
    cyberpi.display.show_label("A = GO", 16, 0, 0, 0)
    cyberpi.display.show_label("B = STOP", 16, 0, 20, 1)
    cyberpi.display.show_label("JOY DOWN = STOP", 16, 0, 40, 2)

def stop():
    cyberpi.led.off()
    mbot2.EM_stop("all")
    cyberpi.stop_all()
    
@event.is_press('a')
def main():
    
@event.is_press('b')
def main2():
```

A universal STOP command is defined in this setup cdoe; which when setup within a WHILE True: statement, it can always check if the joystick has been pulled down or not, then break out of the while True loop when the user wants. 

``` Python 
    while True:
        if mbuild.quad_rgb_sensor.get_color_sta("L1", 1) == "red":
            break
        if cyberpi.controller.is_press("down"):
            break
        time.sleep(0.02)
    stop()
```

# 2.2 | Brainstorm of how the Game should be played. 

- Starting Position: With the wheels of the bot on the center circle the bot will directly face one of the goals, the red one specifically. 

- Scoring the Black Puck: From the starting position just drive sraight, accelerating the entire time, until the RGB sensor detects the solid black line. Upon which it will start decelerating right before (maually coded), then stop abruptly to fling the blakc puck forward before the gates can close for the first time. 

- Scoring the Red Pucks: From the launching of the black Puck, the robot will turn 90 degrees to the left then proceed to line follow the black line around the course. The robot will take this course until it has detected on the outer sensors that it has gone over a blue line, then a red line, then another blue line. And then at the second blue line the robot will turn 90 degrees and switch to line following the blue line. And when it comes to the intersection of the black and blue line, it will turn 90 degrees towards the second red puck. After a time delay and the robot picks up the second red puck, it will drive straight to launch both the red pucks through the gate, waiting if the gate is down from the distance sensor. 

- Scoring the blue pucks: Scoring the blue pucks follows the exact same process as the red pucks, with a few turns mirrored for the field. 

- Finish game after the all pucks have been scored.

# 2.3 | Personal Time Spent on Project for Week 2

| Date | Hours Spent | What was done |
| --- | --- | --- |
| 11/22 | ~2 | Reccalculated the dt variable of the line following PID loop so it is accurate to the actual runtime of the code. | 
| 11/29 | ~1 | Worked with someone to create a plugin for VS code to make uploading code to the Mbot2 a lot more streamlined. |
| 12/1 | ~1 | Met with Partner for the project during class to look over what code was made, with plans for working on the robot; mainly due to a connection issue, on 12/2. 
| 12/1 | ~1 | Brainstorming what sequence of events should happen to score the pucks into the goals and how the main game should be played. |
| 12/1 | ~1 | Finished out Week 2s Engineering Notebook; and obtained a markdown to pdf plugin for Vscode. |

# 2.4 | Reflection Questions for Week 2

1: What is the status of the overall progress? What still needs to be accomplished?

Answer(s): Currently the overall progress is alright; the line following is fully flushed out. And a rough total plan for how the final code file is thought out with a good idea about how the game is played. Currently we do not have functional code that manipulates the puck and looks for a goal opening. And a big thing is that asynchronus actions should be figured out for the robot so we can complete more than one action at a time, as well as figuring out how to utilize the onboard gyroscope that I believe is on there. 

2: What subtask have you been working on this week and how is that going? What have you contributed to the code in the past week?.

Answer(s): My two main focuses have been to tune the PID line following function and come up with the main game plan. Currently I have just contributed the extra edits that are needed for the line following program this week. 

3: How has your team kept each other in the loop about your progress? Describe how well your team is functioning. 

Answer(s): Currently we have kept communication to Discord as we work on things in parallel. So far we have semi-functioned as team due to us not meeting at the original agreed upon class time. 

4: What are the goals for the upcoming week and what needs to be done to meet those goals?

Answer(s): The current goal is to have the robot manipulating a puck and possibly scoring it within the correct goal. For this we need code that will run basic tasks such as "Turn x degrees" or "Drive x distance" as different functions so that they can be called in one file.

# 3.0 | Week 3

Week three was spent planning and implementing as many things 

# 3.1 | What Plans were assigned to both people

Connor 
    - Linefollowing with other color states
    - Gyroscope PID loop when turning.
    - 3D print shovel 

Jalal
    - Plan with preset functions.
    - Acceleration and decceleration at full speed (add in x distance to travel)
    - finalize shooting black puck

# 3.2 | Current Code Additions

The main function of the program houses just the breakout of the various steps along the entire journey. This helps to simplify the main program and not clog it up, also useful for planning. 

``` python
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
```

A simple drive straight function that goes the distance that the user inputs; with an initial acceleration curve.

``` python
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
```

Simple turn function for the robot to turn to an exact angle.

``` python
    def turn(angle):
        rpm = 50
        t = (WHEELBASE * abs(angle)) / (6 * rpm * D_W)
        speed = rpm if angle > 0  else -rpm

        mbot2.EM_set_speed(speed, "EM1")
        mbot2.EM_set_speed(speed, "EM2")
        time.sleep(t)

        # Stop the motors when exiting the loop
        mbot2.EM_stop("all")
```

Line Following function updated with a way to calculate the different degrees needed to rotate the wheels such that a inputed distance value is met. 

``` python
    # Set the target distance of the robot to degrees of of turning the wheels
    target_degrees = (distance/WHEEL_CIRC) * 360
    mbot2.EM_reset_angle("all")
```
And within the While loop of the PID: 

``` python
    # Checking if what angle both of the motors are at
        left_deg = mbot2.EM_get_angle("EM1")
        right_deg = mbot2.EM_get_angle("EM2")
        traveled_deg = (left_deg - right_deg) / 2.0

        # Exiting the while loop when the correct degrees is traveled. 
        if traveled_deg >= target_degrees:
            break
```

A function that will brake for the motors to give the pucks a little push out of the robots grasp (currently unused)

``` python 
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
```
This function keeps on driving at a set speed until the robot sees a black line that floods all four RGB sensors. 

``` python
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
```

The Scoring of as puck is actually scoring both pucks at once, since the robot goes from one side of the field to the other. It takes the input of the user of the speed and the degrees for the dc motor to spin; then starts driving until a certain distance is met from the utlrasonic sensor; Once that Condition is met it stops driving, then flicks the pucks into the goal. 

``` python
def score_puck(speed, motor_deg):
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
```


# 3.3 | Personal Time Spent on Project for Week 3

| Date | Hours Spent | What was done |
| --- | --- | --- |
| 12/3 | ~2 | Worked on multithreading to attempt to run multiple pid loops while the robot was running|
| 12/3 | ~2 | Multithreading did not work; so I attempted to run case checking for different lines and intersections|
| 12/4 | ~3 | Case checking the intersections failed to work at speed so went to work on adding in functions for turning, going straight, and line following x distance. |
| 12/8 | 3 | line following with distance, turning function, hard brake functions, seeing line function; also created the final main.py file for competition|
| 12/8 | Rearranged Lego Pieces; Added in the DC Motor Support (Mechancial Bits)|
| 12/8 | Created scoring puck function; added in acceleration and deaccelerations for the needed functions. |

# 3.4 | Reflection Questions

1. What is the overall progress of the Robot?

Answer(s): Currently the entire codebase as a structure is built; the specifics within the code are in need of fixing, for example certain distances and whatnot must be figured out, that is not within the drawing above. And the functionality of the arm has been given along with added supports to catch the puck when turning right. 

2. What is the status of your subtasks? What have you contributed to the code in the past week?

Answer(s): My subtasks were completed; but more in the sense that they were not functional with the robot system. I then went onto tackle everything to get the robot fully functional and ready to run on 12/10

3. How has you team each other in the loop about your progress? How has work been redistributed so everyone has a task to contribute?

Answer(s): Currently it has been purley over discord with communication. The work was initial distributed fine; however after getting the code in a non-functioning state I had decided to move on to meet the deadline. 

4. What is the expectation for the competition. What still needs to be accomplished?

Answer(s): Current Expectations are to have the entire game done for maximum points. Currently just rigours testing is needed.


# 4.0 | Final Week 4

Currently this is the following plan to score all 5 pucks; 

Follow the lines around the track until the first red puck is equipped; then the robot turns and beelines for the other half of the field and hop back on the line. Drive on the line with line following until the robot collects the second red puck. The robot becomes parrellel with the goal, then executes the score goal function to deposit the two red pucks into the goal.
![Figure 2](<Photos for Notebook\Collect_red.png>)

Once those are scored the robot then drives around most of the course and collects both blue pucks; when it has ahold of the second blue puck it turns around to line up for the score puck function then it wil deposit both of the blue pucks into the respective goal. Upon the completion and return to line from the score puck function the robot will turn 180 degrees and just drive straight until the black puck is scored into the opposite goal. 
![Figure 3](<Photos for Notebook\Collect_blue.png>)

This run on a theory level full functions and scores all the pucks for maximum points (22), however the real world result differd enough that the entire plan was literally taken of course. 

# 4.1 | Code contributions

Created a seperate fucntion within the program that once the robot is lined up with the goal, it will turn into it, wait until the gate is open, then socre the puck and reverse out of the goal area and hop back on the line.

``` python
def score_puck(turn_1, turn_2):
    # Turn into the goal scoring
    if turn_1 != 0:
        turn(turn_1)

    go_straight(APPROACH_DIST, 40)

    # wait until the gate is open
    open_count = 0
    while open_count < 3:
        if mbuild.ultrasonic2.get(1) > DIST_FROM_GOAL:
            open_count += 1
        else:
            open_count = 0
        time.sleep(0.05)

    # # Drive into and away from goal
    go_straight(15, 40)
    # Delay
    time.sleep(0.1)
    go_straight(-15, 40)

    # Turn around
    turn(180)

    # Go back to line
    go_straight(APPROACH_DIST, 40)

    # Turn onto line.
    if turn_2 != 0:
        turn(turn_2) 
```

I attempted a test to see if the robot line following distance was incorrect, it was with the robot leaving about 1 meter of space behind on the line where it was supposed to be after running the length of the line follow. A lot of time was spent in measuring and trial and error to get the robot to behave as intended. 

``` python

    go_straight(23.496, 40)
    turn(90)
    line_follow_distance(loop_dist)
    turn(-90)
    # score_puck(-90, -90)

    # Previous Methodology for running the Course. 
    # go_straight(23.496, 40)
    # turn(90)
    # line_follow_distance(87.425)
    # turn(90) # 74.4
    # go_straight(150.295, 40)
    # turn(29.4)
    # line_follow_distance(dist_1)
    # # score_puck(-90, -90)
    # # line_follow_distance(dist_2)
    # # turn(180)
    # # line_follow_distance(30.48)
    # # score_puck(90, 90)
    # # go_straight(172.72, 90)
    # # score_puck(0,0)

```

The Turn function is now fully equipped with a PID loop so that the robot will turn to a desired angle within .35 of a degree; with most of that error coming from the physical aspects of the robot. 

``` python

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
```

# 4.2 | Personal Time Spend on project Week 4

| Date | Hours Spent | What was done |
| --- | --- | --- |
| 12/10 | 2 hours | During class; attempted PID loop control and trying to figrue out what can be done to attempt a run. |
| 12/10 | 1.5 hours | Finally figured out PID loop for the GYRO, applied and tested; Working on fixing the scoring of the puck. |
| 12/14 | 4 hours | Attempted to fully flush out finalized program with the main function; it did not work unforunately due to possible arc calculations? |



# 4.3 | Reflection Questions

1. How did the competition go? Wheter or not you were successful, what would you have done if you had more time?

Answer(s): Unforunately the competition went bad. The robot and the codebase4 was not in a state that would have successfully scored points; with the exception of 6 points for scoring the black puck, and scoring it "last". If I had more time with this project I would have tried to figure out the root cuase as to why the current logic is not functional so I can apply it.

2. What did you contribute to the final code of the robot? What lessons have you learned about working with programming?

Answer(s):Currently all my contributations for the finalized code has come from myself. I have learned that sometimes going the extreme and trying to troubleshoot the smaller things is a waste of time in the grand scheme of things.

3. What lessons have you learned about how to have a positive team experience?

Answer(s): A Positive team experience can be had within a project when the skills that are required to meet the project parameters are delt out to everyone equally and everyone is able to take 