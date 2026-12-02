import event, time, cyberpi, mbuild, mbot2

@event.start
def on_start():
    cyberpi.console.clear()
    cyberpi.console.println("A to run")
    cyberpi.console.println("Down to Stop")

@event.is_press('a')
def is_btn_press():
    # Actually setting ColorCount to a starting variable so the while loop can run
    ColorCount = 0
    # Setting the speed outside of the loop lets it run while the checks on the line colors are happening
    mbot2.drive_speed(50,-50)
    # a value of true or false for the check if the line is black is added
    is_black = False
    ColorSense = mbuild.quad_rgb_sensor.get_color_sta("R2",1)
    while ColorCount <= 2:
        mbot2.drive_speed(50,-50)
        # Fixed a misspelling here colorsense to ColorSense plus a check for if the line state is true
        if ColorSense == "black" and not is_black:
            ColorCount += 1
            is_black = True
        # Added in checker for if the color is not black
        elif ColorSense != "black":
            is_black = False

        # delay to let the loop run without any lost data
        time.sleep(0.01)

    # Stop command
    stop()

@event.is_press('down')
def is_joy_press():
    stop()

# Added in a function that calls for the robot to stop what it is doing
def stop():
    cyberpi.console.println("Stop activated")
    mbot2.EM_set_power(0,"ALL")
    cyberpi.stop_all()