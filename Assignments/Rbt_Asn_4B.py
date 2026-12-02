import event, time, cyberpi, mbuild, mbot2

@event.start
def on_start():
    cyberpi.console.clear()
    cyberpi.console.println("A to run")
    cyberpi.console.println("Down to Stop")

@event.is_press('a')
def is_btn_press():
    mbot2.servo_add(90, “S1”)
    angle = mbot2.servo_get(“S1”)
    cyberpi.console.print(“A ”)
    cyberpi.console.println(angle)
    time.sleep(1)

    mbot2.servo_set(135, “S1”)
    angle = mbot2.servo_get(“S1”)
    cyberpi.console.print(“B ”)
    cyberpi.console.println(angle)
    time.sleep(1)

    mbot2.servo_add(45, “S1”)
    angle = mbot2.servo_get(“S1”)
    cyberpi.console.print(“C ”)
    cyberpi.console.println(angle)
    time.sleep(1)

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