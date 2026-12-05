import time 
import event
import cyberpi
import mbot2
import mbuild

def read_rgb_colors():
    # Sets the different sensors to their respective names in a single list
    sensor_names = ("L2", "R2")
    # Run through the 4 sesnors and output the current value as an array
    return [mbuild.quad_rgb_sensor.get_color_sta(sensor) for sensor in sensor_names]

@event.start
def setup():
    cyberpi.display.show_label("A = GO", 16, 0, 0, 0)
    cyberpi.display.show_label("B = STOP", 16, 0, 20, 1)

@event.is_press('a')
def main():
    time.sleep(2.0)
    line_follow_black(["red", "red"])
    stop()

def stop():
    cyberpi.led.off()
    mbot2.EM_stop("all")
    cyberpi.stop_all()

def line_follow_black(stop_pattern=None):

    # Setting the Color of the LEDS so that the colored line shows as black. 
    # mbuild.quad_rgb_sensor.set_led(led_color, 1)
    # Variables and Tuning parameters
    base_power = 30.0  #Default speed when on a 'true' straight line
    kp = 27.5 # proportional gain
    ki = 0.85 # integral gain
    kd = 0.0 # derivative gain

    accumulated_integral = 0.0
    previous_error = 0.0
    last_seen_side = 1 # A value to rember if the line was seen to the left or the right via 

    last_time = cyberpi.timer.get()
    # Main Line following loop
    while True:
        colors = read_rgb_colors()
        # If the pattern that is stopping is recongized then stop line following
        if stop_pattern is not None and stop_pattern in colors:
            break

        # This is to get the sensor reading from the line. 
        line_state = mbuild.quad_rgb_sensor.get_line_sta("all", 1)

        # Get th current time from the cyber pi. 
        current_time = cyberpi.timer.get()
        # Set the dt variable of the pid loop to the difference between the current time and last know time. 
        dt = current_time - last_time
        # If dt ever becomes less than or zero, set cycle to 1ms
        if dt <= 0:
            dt = 0.001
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

def line_follow_red(stop_pattern=None):
    # Setting the Color of the LEDS so that the colored line shows as black. 
    mbuild.quad_rgb_sensor.set_led("blue", 1)
  
    # Variables and Tuning parameters
    base_power = 40.0  #Default speed when on a 'true' straight line
    kp = 95.0 # proportional gain
    ki = 0.0 # integral gain
    kd = 2.6 # derivative gain

    accumulated_integral = 0.0
    previous_error = 0.0
    last_seen_side = 1 # A value to rember if the line was seen to the left or the right via 

    last_time = 0.0
    # Main Line following loop
    while True:
        # function to read the rgb values of the color sensor
        read_rgb_colors()
        # If the pattern of the sensor is seen then stop line following
        if stop_pattern is not None and read_rgb_colors() == stop_pattern:
            break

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

def line_follow_blue(stop_pattern=None):
    # Setting the Color of the LEDS so that the colored line shows as black. 
    mbuild.quad_rgb_sensor.set_led("red", 1)

    # Variables and Tuning parameters
    base_power = 40.0  #Default speed when on a 'true' straight line
    kp = 95.0 # proportional gain
    ki = 0.0 # integral gain
    kd = 2.6 # derivative gain

    accumulated_integral = 0.0
    previous_error = 0.0
    last_seen_side = 1 # A value to rember if the line was seen to the left or the right via 

    last_time = 0.0
    # Main Line following loop
    while True:
        # function to read the rgb values of the color sensor
        read_rgb_colors()
        
        # If the pattern of the sensor is seen then stop line following
        if stop_pattern is not None and read_rgb_colors() == stop_pattern:
            break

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

# End of Line Following Code