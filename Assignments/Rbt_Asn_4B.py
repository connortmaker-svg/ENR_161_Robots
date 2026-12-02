import event, time, cyberpi, mbuild, mbot2

@event.start
def on_start():
    cyberpi.console.clear()
    cyberpi.console.println("A to run")
    cyberpi.console.println("Down to Stop")

@event.is_press('a')
def is_btn_press():
    # Starting at a heading of zero degrees being the motor arm facing upwards

    # Stack of code to turn the motor 90 from the rest position.
    mbot2.servo_add(90, “S1”)
    angle = mbot2.servo_get(“S1”)
    cyberpi.console.print(“A ”)
    cyberpi.console.println(angle)
    time.sleep(1)

    # Sets the servo to go to the ABSOLUTE position of 135 degrees 
    # Arm is pointing to the left and down
    mbot2.servo_set(135, “S1”)
    angle = mbot2.servo_get(“S1”)
    cyberpi.console.print(“B ”)
    cyberpi.console.println(angle)
    time.sleep(1)

    # This adds a position 45 degrees to the absolute 135
    # Arn us pointing straight down at 180 deg
    mbot2.servo_add(45, “S1”)
    angle = mbot2.servo_get(“S1”)
    cyberpi.console.print(“C ”)
    cyberpi.console.println(angle)
    time.sleep(1)

    # Final motor adds a negative value to the 180 
    # arm will be pointing to the Left straight at 90 deg
    mbot2.servo_add(-90, “S1”)
    angle = mbot2.servo_get(“S1”)
    cyberpi.console.print(“D ”)
    cyberpi.console.println(angle)

@event.is_press('down')
def is_joy_press():
    stop()

def stop():
    cyberpi.console.println("Stop activated")
    mbot2.EM_set_power(0,"ALL")
    cyberpi.stop_all()