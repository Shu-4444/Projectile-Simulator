import math
from math import cos, sin


#variable
g = 9.81
MAX_SPEED = 1000
dt = 0.001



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

def calculate(speed, angle, g):
    every_x =[]
    every_y = []
    every_t = []

    horizontal_speed = speed * cos(math.radians(angle))
    vertical_speed = speed * sin(math.radians(angle))
    time_of_flight = 2 * vertical_speed / g


    x = 0
    y = 0
    t = 0
    while True:
        new_t = t + dt
        if new_t < time_of_flight:
            x += horizontal_speed * dt
            vertical_speed -= g * dt
            y += vertical_speed*dt
            t = new_t
            every_x.append(x)
            every_y.append(y)
            every_t.append(t)
        else:
            break
    return every_y,every_x,every_t


def main():
    speed = launch_speed()
    angle = launch_angle()
    every_y, every_x, every_t =calculate(speed,angle,g)
    print(f"The time of flight is: {every_t[-1]:.2f} seconds")
    print(f"Maximum height reached is {max(every_y):.2f} meters")
    print(f"Range is {max(every_x):.2f} meters")


main()