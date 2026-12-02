import event, time, cyberpi, mbuild, mbot2

@event.start
def on_start():
    cyberpi.console.clear()
    cyberpi.console.println("A to run")
    cyberpi.console.println("Down to Stop")

@event.is_press('a')
def is_btn_press():
    ColorSense = mbuild.quad_rgb_sensor.get_color_sta("R2",1)
    while ColorCount<=2:
        mbot2.drive_speed(50,-50)
        if colorSense == "black":
            ColorCount +=1
    cyberpi.console.println("Stop activated")
    mbot2.EM_set_power(0,"ALL")
    cyberpi.stop_all()

@event.is_press('down')
def is_joy_press():
    cyberpi.console.println("Stop activated")
    mbot2.EM_set_power(0,"ALL")
    cyberpi.stop_all()