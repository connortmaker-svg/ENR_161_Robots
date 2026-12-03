import time 
import event
import cyberpi
import mbot2
import mbuild

def read_rgb_colors():
    # Sets the different sensors to their respective names in a single list
    sensor_names = ("L2", "L1", "R1", "R2")
    # Run through the 4 sesnors and output the current value as an array
    return [mbuild.quad_rgb_sensor.get_color_sta(sensor) for sensor in sensor_names]

@event.start
def setup():
    
@event.is_press('a')
def main():
    cyberpi.broadcast("Get Colors")
    cyberpi.broadcast("Drive Forwards")
     

@event.recieve("Get Colors")
def get_Colors():
    while True:
        # Display the Different Colors while running
        cyberpi.display.show_label("\n".join(read_rgb_colors()), 12, 0, 0, 0)
        # A delay for the values to update as fast as possible with the sensor.
        time.sleep(0.2)

@event.recieve("Drive Fowards")
def drive_forwards():
    while True:
        mbot2.forward(40, 1)
        time.sleep(0.05)