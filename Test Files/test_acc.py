import time 
import event
import cyberpi
import mbot2
import mbuild

@event.start
def setup():
    cyberpi.display.show_label("A = GO", 16, 0, 0, 0)
    cyberpi.display.show_label("B = STOP", 16, 0, 20, 1)

left_m = "EM1"
right_m = "EM2"

@event.is_press('a')
def main():
    accel()

# STOP ALL FUNCTION
@event.is_press('b')
def stop():
    cyberpi.led.off()
    mbot2.EM_stop("all")
    cyberpi.stop_all()

def accel():
    
