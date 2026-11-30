import math  # noqa: I001
from math import cos, sin
import matplotlib
matplotlib.use('QtAgg')
import matplotlib.pyplot as plt  # noqa: I001
from matplotlib import ticker
import mplcursors

plt.style.use(["dark_background", "fast"])


#variable
g = 9.81
MAX_SPEED = 1000
dt = 0.01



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
    every_x =[0.0]
    every_y = [0.0]
    every_t = [0.0]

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
    fig, graph = plt.subplots()  # noqa: RUF059
    graph.plot( every_x, every_y, linewidth = 1,)
    graph.grid(True, linestyle = '-', alpha = 0.6, )
    graph.set_xlim(left=0)
    graph.set_ylim(bottom=0)
    graph.set_xlabel("Distance(m)")
    graph.set_ylabel("Height(m)")
    graph.set_title("Height over distance graph")
    max_x, max_y = max(every_x), max(every_y)
    graph.xaxis.set_major_locator(ticker.MultipleLocator(1 if max_x <= 25 else round(max_x/15)))
    graph.yaxis.set_major_locator(ticker.MultipleLocator(2 if max_y <=25 else round(max_y/15)))
    mplcursors.cursor(hover =True)
    plt.savefig('Projectile_path.png')    
    plt.show()

main()