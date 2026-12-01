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
    