import math
from math import cos, sin


#variable
g = 9.81
MAX_SPEED = 1000




def launch_speed():
    while True:
        try:
            speed = float(input("What is the launch speed (meters per second): "))
            if speed <= 0 or speed > MAX_SPEED:
                print("Please enter a proper speed (above 0 and up to 1000)")
                continue
            return speed
        except ValueError:
            print("Please enter a numerical value")
            continue

def launch_angle():
    while True:
        try:
            angle = float(input("What is launch angle (in degrees): "))
            if angle < 0 or angle > 90:
                print("Please enter a proper angle (between 0 to 90 degrees)")
                continue
            return angle
        except ValueError:
            print("Please enter a proper numerical value")
            continue

def main():
    speed = launch_speed()
    angle = launch_angle()
    horizontal_speed = speed * cos(math.radians(angle))
    vertical_speed = speed * sin(math.radians(angle))
    time_of_flight = 2 * vertical_speed / g
    maximum_height = vertical_speed**2 / (2 * g)
    range_of_flight = horizontal_speed  * time_of_flight

    print(f"The time of flight is: {time_of_flight:.2f} seconds")
    print(f"Maximum height reached is {maximum_height:.2f} meters")
    print(f"Range is {range_of_flight:.2f} meters")

main()






















