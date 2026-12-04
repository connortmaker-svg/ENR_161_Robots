import time 
import event
import cyberpi
import mbot2
import mbuild

DRIVE_SPEED = 40
TARGET_PATTERN = ["red", "black", "black", "red"]
def read_rgb_colors():
    # Sets the different sensors to their respective names in a single list
    sensor_names = ("L2", "L1", "R1", "R2")
    # Run through the 4 sesnors and output the current value as an array
    return [mbuild.quad_rgb_sensor.get_color_sta(sensor) for sensor in sensor_names]

@event.start
def setup():
    cyberpi.display.show_label("A = GO", 16, 0, 0, 0)
    
@event.is_press('a')
def main():
    get_Colors(TARGET_PATTERN, DRIVE_SPEED)
    
def get_Colors(target_pattern, speed):
    mbot2.forward(speed)
    while True:
        colors = read_rgb_colors()
        cyberpi.display.show_label("\n".join(colors), 12, 0, 0, 0)
        if colors == target_pattern:
            mbot2.EM_stop("ALL")
            break
        time.sleep(0.02)

