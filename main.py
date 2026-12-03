import math  # noqa: I001
from math import cos, sin
import matplotlib
matplotlib.use('QtAgg')
import matplotlib.pyplot as plt  # noqa: I001
from matplotlib import ticker
import mplcursors
from pathlib import Path

plt.style.use(["dark_background", "fast"])


#variable
gravity_planets = {   #gravity is meters per second squared
    'mercury' : 3.70,
    'venus' : 8.87,
    'earth' : 9.81,
    'mars' : 3.71,
    'jupiter' : 24.79, 
    'saturn' : 10.44,
    'uranus' : 8.69 ,
    'neptune' : 11.15
}
gravity_moons = {
    'io' : 1.80,
    'moon' : 1.62,
    'ganymede' : 1.43,
    'titan' : 1.35,
    'europa' : 1.31,
    'callisto' : 1.24,
    'triton' : 0.78,
    'enceladus' : 0.11,
    'phobos' : 0.0057
}
MAX_SPEED = 1000
dt = 0.01


# defs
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

def launch_height():
    while True:
        height = input("Please enter launch height: ").strip()
        if height.isnumeric() == False:
            print("Please enter a proper launch height")
            continue
        if int(height) < 0 or int(height) > 10000:
            print("Please only input values above 0 to 10000 meters")
            continue
        if int(height) >= 0 and int(height) <= 10000:
            break
    height = int(height)
    return height

def calculate(speed,g):
    while True:
        option = input("Do you wish to use your own angle (type '1') or use multiple angles(type '2'): ").strip()
        if option.isnumeric() == False:
            print("Please enter a numerical value")
            continue
        if int(option) < 1 or int(option) > 2:
            print("Please enter a value between 1 and 2")
            continue
        if int(option) >= 1 and int(option) <= 2 :
            break

    if isinstance(g, float):
        if option == '1':
            while True:
                try:
                    angle = float(input("What is launch angle (in degrees): "))
                    if angle < -90 or angle > 90:
                        print("Please enter a proper angle (between -90 to 90 degrees)")
                        continue
                    break
                except ValueError:
                    print("Please enter a proper numerical value")
                    continue
            while True:
                option = input("Would you like to launch from a height (type '1') or from the ground(height = 0)(type '2'): ").strip()
                if option.isnumeric() == False:
                    print("Please type a number")
                    continue
                if int(option)< 1 or int(option) > 2:
                    print("Please choose a value between 1 and 2")
                    continue
                if int(option) >= 1 and int(option) <= 2:
                    break
            if option == '1':
                height = launch_height()
            if option == '2':
                height = 0.0
            while angle < 0:
                if height == 0:
                    print("You must choose a height as your angle is below 0")
                    height = launch_height()
                    continue
                elif height > 0:
                    break
            every_x =[0.0]
            every_y = [height]
            every_t = [0.0]

            horizontal_speed = speed * cos(math.radians(angle))
            vertical_speed = speed * sin(math.radians(angle))
            time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2 *g * height)) / g

            t = 0
            while True:
                new_t = t + dt
                if new_t < time_of_flight:
                    x = horizontal_speed * new_t
                    y = height + (vertical_speed*new_t) - (0.5 * g * new_t**2)
                    t = new_t
                    every_x.append(x)
                    every_y.append(y)
                    every_t.append(t)
                else:
                    break
            every_x.append(horizontal_speed * time_of_flight)
            every_y.append(0.0)
            every_t.append(time_of_flight)
            return every_x,every_y,every_t, angle

        if option == '2':
            while True:
                option = input("Do you wish to use your own angles (type '1') or prefixed angles (type '2') or a full simulation(angles 0 to 89) (type '3'): ").strip()
                if option.isnumeric() == False:
                    print("Please enter a numerical value")
                    continue
                if int(option) < 1 or int(option) > 3:
                    print("Please enter a value between 1 and 3")
                    continue
                if int(option) >= 1 and int(option) <= 3 :
                    break

            if option == '1':
                angle = []
                while True:            
                    try:
                        ang = float(input("What is launch angle (in degrees) or type '180' to cancel (must have at least 2 angles inputted to cancel): "))
                        if ang == 180 and len(angle)>= 2:
                            break
                        elif ang == 180 and not len(angle) >= 2:
                            print("Please input at least 2 angles to cancel")
                            continue
                        if ang < -90 or ang > 90:
                            print("Please enter a proper angle (between -90 to 90 degrees)")
                            continue
                        angle.append(ang)
                    except ValueError:
                        print("Please enter a proper numerical value")
                        continue
                angle = set(angle)
                angle = sorted(angle)
                while True:
                    option = input("Would you like to launch from a height (type '1') or from the ground(height = 0)(type '2'): ").strip()
                    if option.isnumeric() == False:
                        print("Please type a number")
                        continue
                    if int(option)< 1 or int(option) > 2:
                        print("Please choose a value between 1 and 2")
                        continue
                    if int(option) >= 1 and int(option) <= 2:
                        break
                if option == '1':
                    height = launch_height()
                if option == '2':
                    height = 0.0
                while min(angle) < 0:
                    if height == 0:
                        print("You must choose a height as your angle is below 0")
                        height = launch_height()
                        continue
                    elif height > 0:
                        break
                every_x ={}
                every_y = {}
                every_t = {}
                for i in angle:
                
                    horizontal_speed = speed * cos(math.radians(i))
                    vertical_speed = speed * sin(math.radians(i))
                    time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*g*height)) / g


                    x = [0.0]
                    y = [height]
                    t = [0.0]
                    pt = 0
                    while True:
                        new_t = pt + dt
                        if new_t < time_of_flight:
                            px = horizontal_speed * new_t
                            py = height + vertical_speed*new_t - (0.5*g*new_t**2)
                            pt = new_t
                            x.append(px)
                            y.append(py)
                            t.append(pt)
                        else:
                            break
                    x.append(horizontal_speed * time_of_flight)
                    y.append(0.0)
                    t.append(time_of_flight)
                    every_x[i] = x
                    every_y[i] = y
                    every_t[i] = t
                return every_x,every_y,every_t, angle

            if option == '2':
                while True:
                    option = input("Would you like to launch from a height (type '1') or from the ground(height = 0)(type '2'): ").strip()
                    if option.isnumeric() == False:
                        print("Please type a number")
                        continue
                    if int(option)< 1 or int(option) > 2:
                        print("Please choose a value between 1 and 2")
                        continue
                    if int(option) >= 1 and int(option) <= 2:
                        break
                if option == '1':
                    height = launch_height()
                if option == '2':
                    height = 0.0
                every_x ={}
                every_y = {}
                every_t = {}
                angle = [15,30,45,60,75]
                for i in angle:
                
                    horizontal_speed = speed * cos(math.radians(i))
                    vertical_speed = speed * sin(math.radians(i))
                    time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*g*height)) / g


                    x = [0.0]
                    y = [height]
                    t = [0.0]
                    pt = 0
                    while True:
                        new_t = pt + dt
                        if new_t < time_of_flight:
                            px = horizontal_speed * new_t
                            py = height + vertical_speed*new_t - (0.5*g*new_t**2)
                            pt = new_t
                            x.append(px)
                            y.append(py)
                            t.append(pt)
                        else:
                            break
                    x.append(horizontal_speed * time_of_flight)
                    y.append(0.0)
                    t.append(time_of_flight)
                    every_x[i] = x
                    every_y[i] = y
                    every_t[i] = t
                return every_x,every_y,every_t, angle

            if option == '3':
                while True:
                    option = input("In your full simulation would you like to test angles 0 to 90 (type '1') or angles 0 to -90 (type '2') or a full simulation of -90 to 90 (type '3') \n(*** Warning - negative angles require a launch height ***):  ").strip()
                    if option.isnumeric() == False:
                        print('Please type a number')
                        continue
                    if int(option) < 1 or int(option) > 3:
                        print("Please choose an option between 1 and 3")
                        continue
                    if int(option) >= 1 and int(option) <= 3:
                        break
                if option == '1':
                    angle = []
                    i = 0
                    while i < 90:
                        angle.append(i)
                        i += 1
                    while True:
                        option = input("Would you like to launch from a height (type '1') or from the ground(height = 0)(type '2'): ").strip()
                        if option.isnumeric() == False:
                            print("Please type a number")
                            continue
                        if int(option)< 1 or int(option) > 2:
                            print("Please choose a value between 1 and 2")
                            continue
                        if int(option) >= 1 and int(option) <= 2:
                            break
                    if option == '1':
                        height = launch_height()
                    if option == '2':
                        height = 0.0
                    every_x = {}
                    every_y = {}
                    every_t = {}
                    for i in angle:
                
                        horizontal_speed = speed * cos(math.radians(i))
                        vertical_speed = speed * sin(math.radians(i))
                        time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*g*height)) / g


                        x = [0.0]
                        y = [height]
                        t = [0.0]
                        pt = 0
                        while True:
                            new_t = pt + dt
                            if new_t < time_of_flight:
                                px = horizontal_speed * new_t
                                py = height + vertical_speed*new_t - (0.5*g*new_t**2)
                                pt = new_t
                                x.append(px)
                                y.append(py)
                                t.append(pt)
                            else:
                                break
                        x.append(horizontal_speed * time_of_flight)
                        y.append(0.0)
                        t.append(time_of_flight)
                        every_x[i] = x
                        every_y[i] = y
                        every_t[i] = t
                    return every_x,every_y,every_t, angle

                if option == '2':
                    angle = []
                    i = 0
                    while -90 < i:
                        angle.append(i)
                        i -= 1
                    while True:
                        height = launch_height()
                        if height <= 0:
                            print("For negative values, there must be height. Hence please enter a height ")
                            continue
                        else:
                            break
                    every_x = {}
                    every_y = {}
                    every_t = {}
                    for i in angle:
                
                        horizontal_speed = speed * cos(math.radians(i))
                        vertical_speed = speed * sin(math.radians(i))
                        time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*g*height)) / g


                        x = [0.0]
                        y = [height]
                        t = [0.0]
                        pt = 0
                        while True:
                            new_t = pt + dt
                            if new_t < time_of_flight:
                                px = horizontal_speed * new_t
                                py = height + vertical_speed*new_t - (0.5*g*new_t**2)
                                pt = new_t
                                x.append(px)
                                y.append(py)
                                t.append(pt)
                            else:
                                break
                        x.append(horizontal_speed * time_of_flight)
                        y.append(0.0)
                        t.append(time_of_flight)
                        every_x[i] = x
                        every_y[i] = y
                        every_t[i] = t
                    return every_x,every_y,every_t, angle

                if option == '3':
                    angle = []
                    i = -90
                    while i < 90:
                        angle.append(i)
                        i += 1
                    while True:
                        height = launch_height()
                        if height <= 0:
                            print("For negative values, there must be height. Hence please enter a height")
                            continue
                        else:
                            break
                    every_x = {}
                    every_y = {}
                    every_t = {}
                    for i in angle:
                
                        horizontal_speed = speed * cos(math.radians(i))
                        vertical_speed = speed * sin(math.radians(i))
                        time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*g*height)) / g


                        x = [0.0]
                        y = [height]
                        t = [0.0]
                        pt = 0
                        while True:
                            new_t = pt + dt
                            if new_t < time_of_flight:
                                px = horizontal_speed * new_t
                                py = height + vertical_speed*new_t - (0.5*g*new_t**2)
                                pt = new_t
                                x.append(px)
                                y.append(py)
                                t.append(pt)
                            else:
                                break
                        x.append(horizontal_speed * time_of_flight)
                        y.append(0.0)
                        t.append(time_of_flight)
                        every_x[i] = x
                        every_y[i] = y
                        every_t[i] = t
                    return every_x,every_y,every_t, angle

    if isinstance(g,dict):
        space_every_x = {}
        space_every_y = {}
        space_every_t = {}

        if option == '1':
            while True:
                try:
                    angle = float(input("What is launch angle (in degrees): "))
                    if angle < -90 or angle > 90:
                        print("Please enter a proper angle (between -90 to 90 degrees)")
                        continue
                    break
                except ValueError:
                    print("Please enter a proper numerical value")
                    continue
            while True:
                option = input("Would you like to launch from a height (type '1') or from the ground(height = 0)(type '2'): ").strip()
                if option.isnumeric() == False:
                    print("Please type a number")
                    continue
                if int(option)< 1 or int(option) > 2:
                    print("Please choose a value between 1 and 2")
                    continue
                if int(option) >= 1 and int(option) <= 2:
                    break
            if option == '1':
                height = launch_height()
            if option == '2':
                height = 0.0
            while angle < 0:
                if height == 0:
                    print("You must choose a height as your angle is below 0")
                    height = launch_height()
                    continue
                elif height > 0:
                    break
            for k,v in g.items():
                every_x =[0.0]
                every_y = [height]
                every_t = [0.0]

                horizontal_speed = speed * cos(math.radians(angle))
                vertical_speed = speed * sin(math.radians(angle))
                time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2 *v * height)) / v

                t = 0
                while True:
                    new_t = t + dt
                    if new_t < time_of_flight:
                        x = horizontal_speed * new_t
                        y = height + (vertical_speed*new_t) - (0.5 * v * new_t**2)
                        t = new_t
                        every_x.append(x)
                        every_y.append(y)
                        every_t.append(t)
                    else:
                        break
                every_x.append(horizontal_speed * time_of_flight)
                every_y.append(0.0)
                every_t.append(time_of_flight)
                space_every_x[k] = every_x
                space_every_y[k] = every_y
                space_every_t[k] = every_t
            return space_every_x, space_every_y, space_every_t, angle

        if option == '2':
            while True:
                option = input("Do you wish to use your own angles(standard for all planets and/or moons) (type '1') or different for different planets and/or moons (type '2')\nor prefixed angles (type '3') or a full simulation(angles 0 to 89) (type '4'): ").strip()
                if option.isnumeric() == False:
                    print("Please enter a numerical value")
                    continue
                if int(option) < 1 or int(option) > 4:
                    print("Please enter a value between 1 and 4")
                    continue
                if int(option) >= 1 and int(option) <= 4 :
                    break

            if option == '1':
                space_every_x = {}
                space_every_y = {}
                space_every_t = {}
                angle = []
                while True:            
                    try:
                        ang = float(input("What is launch angle (in degrees) or type '180' to cancel (must have at least 2 angles inputted to cancel): "))
                        if ang == 180 and len(angle)>= 2:
                            break
                        elif ang == 180 and not len(angle) >= 2:
                            print("Please input at least 2 angles to cancel")
                            continue
                        if ang < -90 or ang > 90:
                            print("Please enter a proper angle (between -90 to 90 degrees)")
                            continue
                        angle.append(ang)
                    except ValueError:
                        print("Please enter a proper numerical value")
                        continue
                while True:
                    option = input("Would you like to launch from a height (type '1') or from the ground(height = 0)(type '2'): ").strip()
                    if option.isnumeric() == False:
                        print("Please type a number")
                        continue
                    if int(option)< 1 or int(option) > 2:
                        print("Please choose a value between 1 and 2")
                        continue
                    if int(option) >= 1 and int(option) <= 2:
                        break
                if option == '1':
                    height = launch_height()
                if option == '2':
                    height = 0.0
                while min(angle) < 0:
                    if height == 0:
                        print("You must choose a height as your angle is below 0")
                        height = launch_height()
                        continue
                    elif height > 0:
                        break
                for k,v in g.items():
                    angle = set(angle)
                    angle = sorted(angle)
                    every_x ={}
                    every_y = {}
                    every_t = {}
                    for i in angle:
                    
                        horizontal_speed = speed * cos(math.radians(i))
                        vertical_speed = speed * sin(math.radians(i))
                        time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*v*height)) / v


                        x = [0.0]
                        y = [height]
                        t = [0.0]
                        pt = 0
                        while True:
                            new_t = pt + dt
                            if new_t < time_of_flight:
                                px = horizontal_speed * new_t
                                py = height + vertical_speed*new_t - (0.5*v*new_t**2)
                                pt = new_t
                                x.append(px)
                                y.append(py)
                                t.append(pt)
                            else:
                                break
                        x.append(horizontal_speed * time_of_flight)
                        y.append(0.0)
                        t.append(time_of_flight)
                        every_x[i] = x
                        every_y[i] = y
                        every_t[i] = t
                    space_every_x[k] = every_x
                    space_every_y[k] = every_y
                    space_every_t[k] = every_t
                return space_every_x,space_every_y,space_every_t, angle

            if option == '2':
                space_every_x = {}
                space_every_y = {}
                space_every_t = {}
                while True:
                    option = input("Would you like to launch from a height (type '1') or from the ground(height = 0)(type '2'): ").strip()
                    if option.isnumeric() == False:
                        print("Please type a number")
                        continue
                    if int(option)< 1 or int(option) > 2:
                        print("Please choose a value between 1 and 2")
                        continue
                    if int(option) >= 1 and int(option) <= 2:
                        break
                if option == '1':
                    height = launch_height()
                if option == '2':
                    height = 0.0
                for k,v in g.items():
                    angle = []
                    while True:            
                        try:
                            ang = float(input("What is launch angle (in degrees) or type '180' to cancel (must have at least 2 angles inputted to cancel): "))
                            if ang == 180 and len(angle)>= 2:
                                break
                            elif ang == 180 and not len(angle) >= 2:
                                print("Please input at least 2 angles to cancel")
                                continue
                            if ang < -90 or ang > 90:
                                print("Please enter a proper angle (between -90 to 90 degrees)")
                                continue
                            angle.append(ang)
                        except ValueError:
                            print("Please enter a proper numerical value")
                            continue
                    while min(angle) < 0:
                        if height == 0:
                            print("You must choose a height as your angle is below 0")
                            height = launch_height()
                            continue
                        elif height > 0:
                            break
                    angle = set(angle)
                    angle = sorted(angle)
                    every_x ={}
                    every_y = {}
                    every_t = {}
                    for i in angle:
                    
                        horizontal_speed = speed * cos(math.radians(i))
                        vertical_speed = speed * sin(math.radians(i))
                        time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*v*height)) / v


                        x = [0.0]
                        y = [height]
                        t = [0.0]
                        pt = 0
                        while True:
                            new_t = pt + dt
                            if new_t < time_of_flight:
                                px = horizontal_speed * new_t
                                py = height + vertical_speed*new_t - (0.5*v*new_t**2)
                                pt = new_t
                                x.append(px)
                                y.append(py)
                                t.append(pt)
                            else:
                                break
                        x.append(horizontal_speed * time_of_flight)
                        y.append(0.0)
                        t.append(time_of_flight)
                        every_x[i] = x
                        every_y[i] = y
                        every_t[i] = t
                    space_every_x[k] = every_x
                    space_every_y[k] = every_y
                    space_every_t[k] = every_t
                return space_every_x,space_every_y,space_every_t, angle

            if option == '3':
                space_every_x = {}
                space_every_y = {}
                space_every_t = {}
                while True:
                    option = input("Would you like to launch from a height (type '1') or from the ground(height = 0)(type '2'): ").strip()
                    if option.isnumeric() == False:
                        print("Please type a number")
                        continue
                    if int(option)< 1 or int(option) > 2:
                        print("Please choose a value between 1 and 2")
                        continue
                    if int(option) >= 1 and int(option) <= 2:
                        break
                if option == '1':
                    height = launch_height()
                if option == '2':
                    height = 0.0
                for k,v in g.items():
                    every_x ={}
                    every_y = {}
                    every_t = {}
                    angle = [15,30,45,60,75]
                    for i in angle:
                    
                        horizontal_speed = speed * cos(math.radians(i))
                        vertical_speed = speed * sin(math.radians(i))
                        time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*v*height)) / v


                        x = [0.0]
                        y = [height]
                        t = [0.0]
                        pt = 0
                        while True:
                            new_t = pt + dt
                            if new_t < time_of_flight:
                                px = horizontal_speed * new_t
                                py = height + vertical_speed*new_t - (0.5*v*new_t**2)
                                pt = new_t
                                x.append(px)
                                y.append(py)
                                t.append(pt)
                            else:
                                break
                        x.append(horizontal_speed * time_of_flight)
                        y.append(0.0)
                        t.append(time_of_flight)
                        every_x[i] = x
                        every_y[i] = y
                        every_t[i] = t
                    space_every_x[k] = every_x
                    space_every_y[k] = every_y
                    space_every_t[k] = every_t
                return space_every_x,space_every_y,space_every_t, angle

            if option == '4':
                while True:
                    option = input("In your full simulation would you like to test angles 0 to 90 (type '1') or angles 0 to -90 (type '2') or a full simulation of -90 to 90 (type '3') \n(*** Warning - negative angles require a launch height ***):  ").strip()
                    if option.isnumeric() == False:
                        print('Please type a number')
                        continue
                    if int(option) < 1 or int(option) > 3:
                        print("Please choose an option between 1 and 3")
                        continue
                    if int(option) >= 1 and int(option) <= 3:
                        break
                space_every_x = {}
                space_every_y = {}
                space_every_t = {}

                if option == '1':
                    while True:
                        option = input("Would you like to launch from a height (type '1') or from the ground(height = 0)(type '2'): ").strip()
                        if option.isnumeric() == False:
                            print("Please type a number")
                            continue
                        if int(option)< 1 or int(option) > 2:
                            print("Please choose a value between 1 and 2")
                            continue
                        if int(option) >= 1 and int(option) <= 2:
                            break
                    if option == '1':
                        height = launch_height()
                    if option == '2':
                        height = 0.0
                    for k,v in g.items():
                        angle = []
                        i = 0
                        while i < 90:
                            angle.append(i)
                            i += 1
                        every_x = {}
                        every_y = {}
                        every_t = {}
                        for i in angle:
                    
                            horizontal_speed = speed * cos(math.radians(i))
                            vertical_speed = speed * sin(math.radians(i))
                            time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*v*height)) / v


                            x = [0.0]
                            y = [height]
                            t = [0.0]
                            pt = 0
                            while True:
                                new_t = pt + dt
                                if new_t < time_of_flight:
                                    px = horizontal_speed * new_t
                                    py = height + vertical_speed*new_t - (0.5*v*new_t**2)
                                    pt = new_t
                                    x.append(px)
                                    y.append(py)
                                    t.append(pt)
                                else:
                                    break
                            x.append(horizontal_speed * time_of_flight)
                            y.append(0.0)
                            t.append(time_of_flight)
                            every_x[i] = x
                            every_y[i] = y
                            every_t[i] = t
                        space_every_x[k] = every_x
                        space_every_y[k] = every_y
                        space_every_t[k] = every_t
                    return space_every_x,space_every_y,space_every_t, angle

                if option == '2':
                    while True:
                        height = launch_height()
                        if height <= 0:
                            print("For negative values, there must be height. Hence please enter a height")
                            continue
                        else:
                            break
                    for k,v in g.items():
                        angle = []
                        i = 0
                        while -90 < i:
                            angle.append(i)
                            i -= 1
                        every_x = {}
                        every_y = {}
                        every_t = {}
                        for i in angle:
                    
                            horizontal_speed = speed * cos(math.radians(i))
                            vertical_speed = speed * sin(math.radians(i))
                            time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*v*height)) / v


                            x = [0.0]
                            y = [height]
                            t = [0.0]
                            pt = 0
                            while True:
                                new_t = pt + dt
                                if new_t < time_of_flight:
                                    px = horizontal_speed * new_t
                                    py = height + vertical_speed*new_t - (0.5*v*new_t**2)
                                    pt = new_t
                                    x.append(px)
                                    y.append(py)
                                    t.append(pt)
                                else:
                                    break
                            x.append(horizontal_speed * time_of_flight)
                            y.append(0.0)
                            t.append(time_of_flight)
                            every_x[i] = x
                            every_y[i] = y
                            every_t[i] = t
                        space_every_x[k] = every_x
                        space_every_y[k] = every_y
                        space_every_t[k] = every_t
                    return space_every_x,space_every_y,space_every_t, angle

                if option == '3':
                    while True:
                        height = launch_height()
                        if height <= 0:
                            print("For negative values, there must be height. Hence please enter a height")
                            continue
                        else:
                            break
                    for k,v in g.items():
                        angle = []
                        i = -90
                        while i < 90:
                            angle.append(i)
                            i += 1
                        every_x = {}
                        every_y = {}
                        every_t = {}
                        for i in angle:
                    
                            horizontal_speed = speed * cos(math.radians(i))
                            vertical_speed = speed * sin(math.radians(i))
                            time_of_flight = (vertical_speed + math.sqrt(vertical_speed**2 + 2*v*height)) / v


                            x = [0.0]
                            y = [height]
                            t = [0.0]
                            pt = 0
                            while True:
                                new_t = pt + dt
                                if new_t < time_of_flight:
                                    px = horizontal_speed * new_t
                                    py = height + vertical_speed*new_t - (0.5*v*new_t**2)
                                    pt = new_t
                                    x.append(px)
                                    y.append(py)
                                    t.append(pt)
                                else:
                                    break
                            x.append(horizontal_speed * time_of_flight)
                            y.append(0.0)
                            t.append(time_of_flight)
                            every_x[i] = x
                            every_y[i] = y
                            every_t[i] = t
                        space_every_x[k] = every_x
                        space_every_y[k] = every_y
                        space_every_t[k] = every_t
                    return space_every_x,space_every_y,space_every_t, angle

def plot_one_world(every_x, every_y,every_t, angle, g):
    while True:
        option = input("Do you want a height over distance graph (type '1') or range over angle graph (type '2'): ").strip()
        if option.isnumeric() == False:
            print("Please enter a numerical value")
            continue
        if int(option) < 1 or int(option) > 2:
            print("Please choose a number between 1 and 2")
        if int(option) >= 1 and int(option) <= 2:
            break

    if isinstance(g, float):

        if option == '1':
            if isinstance(angle, list) and len(angle) <= 0:
                return

            if isinstance(angle, list) and len(angle) > 10:
                output_dir = Path('ALL_PROJECTILE_PATHS/projectile_paths_big')
                output_dir.mkdir(parents=True, exist_ok=True)
                fig, graph = plt.subplots()
                overall_max_x = 0
                overall_max_y = 0
                overall_max_t = 0
                for a, x_values in every_x.items():
                    y_values = every_y.get(a)
                    t_values = every_t.get(a)
                    if y_values is not None:
                        graph.plot(x_values, y_values , linewidth = 1,)
                    overall_max_x = max(overall_max_x,max(x_values))
                    overall_max_y = max(overall_max_y,max(y_values))
                    overall_max_t = max(overall_max_t, max(t_values))
                max_time_angle = max(every_t, key = lambda a: every_t[a][-1])
                max_x_angle = max(every_x, key = lambda a: max(every_x[a]))
                max_y_angle = max(every_y, key=lambda a:max(every_y[a]))
                print(f"The line of angle {max_time_angle}° has the longest travel time of {overall_max_t:.2f}s")
                print(f"The line of angle {max_x_angle}° has the furthest range of {overall_max_x:.2f}m")
                print(f"The line of angle {max_y_angle}° has the highest peak point of {overall_max_y:.2f}m")
                graph.grid(True, linestyle = '-', alpha = 0.6, )
                graph.set_xlim(left=0)
                graph.set_ylim(bottom=0)
                graph.set_xlabel("Distance (m)")
                graph.set_ylabel("Height (m)")
                graph.set_title("Height over distance graph")
                graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                mplcursors.cursor(hover =True)
                file_path = output_dir / "projectile_paths_big.png"
                plt.savefig(file_path)    
                plt.show()

            elif isinstance(angle, list):
                output_dir = Path('ALL_PROJECTILE_PATHS/projectile_paths_small')
                output_dir.mkdir(parents=True, exist_ok=True)
                fig, graph = plt.subplots()
                overall_max_x = 0
                overall_max_y = 0
                for a, x_values in every_x.items():
                    y_values = every_y.get(a)
                    t_values = every_t.get(a)
                    if y_values is not None:
                        graph.plot(x_values, y_values, label = f"{a}°" , linewidth = 1,)
                    overall_max_x = max(overall_max_x,max(x_values))
                    overall_max_y = max(overall_max_y,max(y_values))
                    print(f"\nThe information of line {a}°:")
                    print(f"The time of flight is: {t_values[-1]:.2f} seconds")
                    print(f"Maximum height reached is {max(y_values):.2f} meters")
                    print(f"Range is {max(x_values):.2f} meters")
                graph.grid(True, linestyle = '-', alpha = 0.6, )
                graph.set_xlim(left=0)
                graph.set_ylim(bottom=0)
                graph.set_xlabel("Distance (m)")
                graph.set_ylabel("Height (m)")
                graph.set_title("Height over distance graph")
                graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                mplcursors.cursor(hover =True)
                graph.legend()
                file_path = output_dir / "projectile_paths_small.png"
                plt.savefig(file_path)    
                plt.show()

            if isinstance(angle, float):
                output_dir = Path('ALL_PROJECTILE_PATHS/projectile_path')
                output_dir.mkdir(parents=True, exist_ok=True)
                fig, graph = plt.subplots()
                graph.plot( every_x, every_y, linewidth = 1)
                graph.grid(True, linestyle = '-', alpha = 0.6, )
                graph.set_xlim(left=0)
                graph.set_ylim(bottom=0)
                graph.set_xlabel("Distance (m)")
                graph.set_ylabel("Height (m)")
                graph.set_title("Height over distance graph")
                graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                mplcursors.cursor(hover =True)
                file_path = output_dir / "Projectile_path.png"
                plt.savefig(file_path)    
                plt.show()

        if option == '2':
            if isinstance(angle, list) and len(angle) <= 0:
                return

            if isinstance(angle, list) and len(angle) > 10:
                output_dir = Path('ALL_RANGE_ANGLE_GRAPHS/range_angle_big')
                output_dir.mkdir(parents=True, exist_ok=True)
                fig, graph = plt.subplots()
                overall_max_x = 0
                overall_max_y = 0
                overall_max_t = 0
                ranges =[]
                angles =[]
                for a, x_values in every_x.items():
                    ts_range = max(x_values)
                    ranges.append(ts_range)
                    angles.append(a)
                graph.plot(angles, ranges, linewidth = 1,)
                max_range = max(ranges)
                max_x_angle = max(every_x, key = lambda a: max(every_x[a]))
                print(f"The line of angle {max_x_angle}° has the furthest range of {max_range:.2f}m")
                graph.grid(True, linestyle = '-', alpha = 0.6, )
                graph.set_xlim(left=0)
                graph.set_ylim(bottom=0)
                graph.set_xlabel("Angle (°)")
                graph.set_ylabel("Range (m)")
                graph.set_title("Range over angle graph")
                graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                mplcursors.cursor(hover =True)
                file_path = output_dir / "range_angle_big.png"
                plt.savefig(file_path)    
                plt.show()

            elif isinstance(angle,list):
                output_dir = Path('ALL_RANGE_ANGLE_GRAPHS/range_angle_small')
                output_dir.mkdir(parents=True, exist_ok=True)
                fig, graph = plt.subplots()
                overall_max_x = 0
                overall_max_y = 0
                ranges = []
                angles = []
                for a, x_values in every_x.items():
                    ts_range = max(x_values)
                    ranges.append(ts_range)
                    angles.append(a)
                    print(f"\nThe information of line {a}°:")
                    print(f"Range is {max(x_values):.2f} meters")
                max_range = max(ranges)
                graph.plot(angles, ranges, linewidth = 1,)
                graph.grid(True, linestyle = '-', alpha = 0.6, )
                graph.set_xlim(left=0)
                graph.set_ylim(bottom=0)
                graph.set_xlabel("Angle (°)")
                graph.set_ylabel("Range (m)")
                graph.set_title("Range over angle graph")
                graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                mplcursors.cursor(hover =True)
                file_path = output_dir / 'range_angle_small.png'
                plt.savefig(file_path)    
                plt.show()

            if isinstance(angle, float):
                print("This graph only works for more than one angle")
                return

def plot_multi_world(angle, g, space_every_x, space_every_y, space_every_t):
    while True:
        option = input("Do you want a height over distance graph (type '1') or range over angle graph (type '2'): ").strip()
        if option.isnumeric() == False:
            print("Please enter a numerical value")
            continue
        if int(option) < 1 or int(option) > 2:
            print("Please choose a number between 1 and 2")
        if int(option) >= 1 and int(option) <= 2:
            break

    if isinstance(g, dict):

        if option == '1':
            while True:
                in_option = input("Do you want separate graphs (type '1') or one graph (type '2'): ").strip()
                if in_option.isnumeric() == False:
                    print("Please enter a numerical value")
                    continue
                if int(in_option) < 1 or int(in_option) > 2:
                    print("Please choose a number between 1 and 2")
                if int(in_option) >= 1 and int(in_option) <= 2:
                    break

            if in_option == '1':

                if isinstance(angle, list) and len(angle) <= 0:
                    return

                if isinstance(angle, list) and len(angle) > 10:
                    output_dir = Path('ALL_PROJECTILE_PATHS/projectile_paths_big')
                    output_dir.mkdir(parents=True, exist_ok=True)
                    for k in space_every_x:
                        every_x = space_every_x[k]
                        every_y = space_every_y[k]
                        every_t = space_every_t[k]
                        world = str(k)
                        fig, graph = plt.subplots()
                        overall_max_x = 0
                        overall_max_y = 0
                        for a, x_values in every_x.items():
                            y_values = every_y.get(a)
                            t_values = every_t.get(a)
                            if y_values is not None:
                                graph.plot(x_values, y_values , linewidth = 1,)
                            overall_max_x = max(overall_max_x,max(x_values))
                            overall_max_y = max(overall_max_y,max(y_values))
                        max_x_angle = max(every_x, key = lambda a: max(every_x[a]))
                        max_y_angle = max(every_y, key=lambda a:max(every_y[a]))
                        print(f"In {world}: The line of angle {max_x_angle}° has the furthest range of {overall_max_x:.2f}m")
                        print(f"In {world}: The line of angle {max_y_angle}° has the highest peak point of {overall_max_y:.2f}m")
                        graph.grid(True, linestyle = '-', alpha = 0.6, )
                        graph.set_xlim(left=0)
                        graph.set_ylim(bottom=0)
                        graph.set_xlabel("Distance (m)")
                        graph.set_ylabel("Height (m)")
                        graph.set_title(f"Height over distance graph for {k}")
                        graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                        graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                        mplcursors.cursor(hover =True)
                        file_path = output_dir / f"projectile_paths_big{k}.png"
                        plt.savefig(file_path)    
                    plt.show()

                elif isinstance(angle, list):
                    output_dir = Path('ALL_PROJECTILE_PATHS/projectile_paths_small')
                    output_dir.mkdir(parents=True, exist_ok=True)
                    for k in space_every_x:
                        every_x = space_every_x[k]
                        every_y = space_every_y[k]
                        every_t = space_every_t[k]
                        world = str(k)
                        fig, graph = plt.subplots()
                        overall_max_x = 0
                        overall_max_y = 0
                        for a, x_values in every_x.items():
                            y_values = every_y.get(a)
                            t_values = every_t.get(a)
                            if y_values is not None:
                                graph.plot(x_values, y_values, label = f"{a}°" , linewidth = 1,)
                            overall_max_x = max(overall_max_x,max(x_values))
                            overall_max_y = max(overall_max_y,max(y_values))
                            print(f"\nThe information of line {a}°:")
                            print(f"The time of flight is: {t_values[-1]:.2f} seconds")
                            print(f"Maximum height reached is {max(y_values):.2f} meters")
                            print(f"Range is {max(x_values):.2f} meters")
                        graph.grid(True, linestyle = '-', alpha = 0.6, )
                        graph.set_xlim(left=0)
                        graph.set_ylim(bottom=0)
                        graph.set_xlabel("Distance (m)")
                        graph.set_ylabel("Height (m)")
                        graph.set_title(f"Height over distance graph for {k}")
                        graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                        graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                        mplcursors.cursor(hover =True)
                        graph.legend()
                        file_path = output_dir / f'projectile_paths_small_{k}.png' 
                        plt.savefig(file_path)    
                    plt.show()

                if isinstance(angle, float):
                    output_dir = Path('ALL_PROJECTILE_PATHS/projectile_path')
                    output_dir.mkdir(parents=True, exist_ok=True)
                    for k in space_every_x:
                        every_x = space_every_x[k]
                        every_y = space_every_y[k]
                        every_t = space_every_t[k]
                        world = str(k)
                        fig, graph = plt.subplots()  
                        graph.plot( every_x, every_y, linewidth = 1)
                        graph.grid(True, linestyle = '-', alpha = 0.6, )
                        graph.set_xlim(left=0)
                        graph.set_ylim(bottom=0)
                        graph.set_xlabel("Distance (m)")
                        graph.set_ylabel("Height (m)")
                        graph.set_title(f"Height over distance graph for {k}")
                        graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                        graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                        mplcursors.cursor(hover =True)
                        file_path = output_dir / f"projectile_path_{k}.png"
                        plt.savefig(file_path)    
                    plt.show()

            if in_option == '2':

                if isinstance(angle, list) and len(angle) <= 0:
                    return

                if isinstance(angle, list) and len(angle) > 10:
                    print("Currently this is only for one angle choice.")
                    return

                elif isinstance(angle, list):
                    print("Currently this is only for only one angle choice")
                    return

                if isinstance(angle, float):
                    output_dir = Path('ALL_PROJECTILE_PATHS/projectile_path')
                    output_dir.mkdir(parents=True, exist_ok=True)
                    fig, graph = plt.subplots()
                    name = ''
                    for k in space_every_x:
                        every_x = space_every_x[k]
                        every_y = space_every_y[k]
                        every_t = space_every_t[k]
                        world = str(k)
                        name += '_' + world
                        graph.plot( every_x, every_y,label = f"{world}" ,linewidth = 1)
                    graph.grid(True, linestyle = '-', alpha = 0.6, )
                    graph.set_xlim(left=0)
                    graph.set_ylim(bottom=0)
                    graph.set_xlabel("Distance (m)")
                    graph.set_ylabel("Height (m)")
                    graph.set_title(f"Height over distance graph for {name}")
                    graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                    graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                    mplcursors.cursor(hover =True)
                    graph.legend()
                    file_path = output_dir / f"projectile_path_{name}.png"
                    plt.savefig(file_path)    
                    plt.show()

        if option == '2':
            while True:
                in_option = input("Do you want separate graphs (type '1') or one graph (type '2'): ").strip()
                if in_option.isnumeric() == False:
                    print("Please enter a numerical value")
                    continue
                if int(in_option) < 1 or int(in_option) > 2:
                    print("Please choose a number between 1 and 2")
                if int(in_option) >= 1 and int(in_option) <= 2:
                    break

            if in_option == '1':

                if isinstance(angle, list) and len(angle) <= 0:
                    return

                if isinstance(angle, list) and len(angle) > 10:
                    output_dir = Path('ALL_RANGE_ANGLE_GRAPHS/range_angle_big')
                    output_dir.mkdir(parents=True, exist_ok=True)
                    for k in space_every_x:
                        every_x = space_every_x[k]
                        every_y = space_every_y[k]
                        every_t = space_every_t[k]
                        world = str(k)
                        fig, graph = plt.subplots()
                        overall_max_x = 0
                        overall_max_y = 0
                        ranges =[]
                        angles =[]
                        for a, x_values in every_x.items():
                            ts_range = max(x_values)
                            ranges.append(ts_range)
                            angles.append(a)
                        graph.plot(angles, ranges, linewidth = 1,)
                        max_range = max(ranges)
                        max_x_angle = max(every_x, key = lambda a: max(every_x[a]))
                        print(f"The line of angle {max_x_angle}° has the furthest range of {max_range:.2f}m")
                        graph.grid(True, linestyle = '-', alpha = 0.6, )
                        graph.set_xlim(left=0)
                        graph.set_ylim(bottom=0)
                        graph.set_xlabel("Angle (°)")
                        graph.set_ylabel("Range (m)")
                        graph.set_title(f"Range over angle graph for {k}")
                        graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                        graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                        mplcursors.cursor(hover =True)
                        file_path = output_dir / f'range_angle_big_{k}.png'
                        plt.savefig(file_path)    
                    plt.show()

                elif isinstance(angle,list):
                    output_dir = Path('ALL_RANGE_ANGLE_GRAPHS/range_angle_small')
                    output_dir.mkdir(parents=True, exist_ok=True)
                    for k in space_every_x:
                        every_x = space_every_x[k]
                        every_y = space_every_y[k]
                        every_t = space_every_t[k]
                        world = str(k)
                        fig, graph = plt.subplots()  # noqa: RUF059
                        overall_max_x = 0
                        overall_max_y = 0
                        ranges = []
                        angles = []
                        for a, x_values in every_x.items():
                            ts_range = max(x_values)
                            ranges.append(ts_range)
                            angles.append(a)
                            print(f"\nThe information of line {a}°:")
                            print(f"Range is {max(x_values):.2f} meters")
                        graph.plot(angles, ranges, linewidth = 1,)
                        graph.grid(True, linestyle = '-', alpha = 0.6, )
                        graph.set_xlim(left=0)
                        graph.set_ylim(bottom=0)
                        graph.set_xlabel("Angle (°)")
                        graph.set_ylabel("Range (m)")
                        graph.set_title(f"Range over angle graph for {k}")
                        graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                        graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
                        mplcursors.cursor(hover =True)
                        file_path = output_dir / f'range_angle_small_{k}.png'
                        plt.savefig(file_path)    
                    plt.show()

                if isinstance(angle, float):
                    print("This graph only works for more than one angle")
                    return

            if in_option == '2':

                if isinstance(angle, list) and len(angle) <= 0:
                    return

                if isinstance(angle, list) and len(angle) > 10:
                    print("In development.")

                elif isinstance(angle,list):
                    print("In development")

                if isinstance(angle, float):
                    print("This graph only works for more than one angle")
                    return

def gravity_change():
    while True:
        option = input("Would you like to compare with planets (type '1') or compare with moons (type '2') or compare between both moons and planets (type '3'): ").strip()
        if option.isnumeric() == False:
            print('Please type a proper word')
            continue
        if int(option) < 1 or int(option) > 3:
            print("Please enter a number between 1 and 3")
            continue
        if int(option)>= 1 and int(option) <= 3:
            break

    if option == '1':
        while True:
            in_option = input("Would you like to use 1 planet (type '1') or compare between multiple planets (type '2'): ").strip()
            if in_option.isnumeric() == False:
                print('Please type a proper word')
                continue
            if int(in_option) < 1 or int(in_option) > 2:
                print("Please enter a number between 1 and 2")
                continue
            if int(in_option)>= 1 and int(in_option) <= 2:
                break

        if in_option == '1':
            print("These are the planets")
            for k, v in gravity_planets.items():
                print(f"Planet {k} = {v}m/s²")
            while True:
                planet = input("Choose your planet: ").strip().lower()
                if planet.isalpha() == False:
                    print("Please type a proper word.")
                    continue
                if planet not in gravity_planets:
                    print("Please choose a planet")
                    continue
                if planet in gravity_planets:
                    break
            print(f"You have chosen planet {planet}")
            g = gravity_planets[planet]
            return g

        if in_option == '2':
            g ={}
            print("These are the planets")
            for k, v in gravity_planets.items():
                print(f"Planet {k} = {v}m/s²")
            while True:
                try:
                    planet = str(input("Please enter the planet you wish to add or type 'cancel' to cancel: ")).strip().lower()
                    if planet == 'cancel' and len(g) >= 2:
                        break
                    elif planet == 'cancel' and len(g) < 2:
                        print("Please enter 2 or more planets to cancel")
                        continue
                    if planet not in gravity_planets:
                        print("There is no such planet in the files. Please use the provided planets")
                        continue
                    g_planet = gravity_planets[planet]
                    g[planet] = g_planet
                except ValueError:
                    print("Please type a planet")
                    continue
            print("These are your planets")
            for k,v in g.items():
                print(f"{k} = {v}m/s²")
            return g

    if option == '2':
        while True:
            in_option = input("Would you like to use 1 moon (type '1') or compare between multiple moon (type '2'): ").strip()
            if in_option.isnumeric() == False:
                print('Please type a proper word')
                continue
            if int(in_option) < 1 or int(in_option) > 2:
                print("Please enter a number between 1 and 2")
                continue
            if int(in_option)>= 1 and int(in_option) <= 2:
                break

        if in_option == '1':
            print("These are the moons")
            for k, v in gravity_moons.items():
                print(f"Moon {k} = {v}m/s²")
            while True:
                moon = input("Choose your moon: ").strip().lower()
                if moon.isalpha() == False:
                    print("Please type a proper word")
                    continue
                if moon not in gravity_moons:
                    print("Please choose a moon")
                    continue
                if moon in gravity_moons:
                    break
            print(f"You have chosen moon {moon}")
            g = gravity_moons[moon]
            return g

        if in_option == '2':
            g = {}
            print("These are the moons")
            for k, v in gravity_moons.items():
                print(f"Moon {k} = {v}m/s²")
            while True:
                try:
                    moon = str(input("Please enter the moon you wish to add or type 'cancel' to cancel: ")).strip().lower()
                    if moon == 'cancel' and len(g) >= 2:
                        break
                    elif moon == 'cancel' and len(g) < 2:
                        print("Please enter 2 or more moons to cancel")
                        continue
                    if moon not in gravity_moons:
                        print("There is no such moon in the files. Please use the provided moons")
                        continue
                    g_moon = gravity_moons[moon]
                    g[moon] = g_moon
                except ValueError:
                    print("Please type a moon")
                    continue
            print("These are the moons you have chosen")
            for k,v in g.items():
                print(f"{k} = {v}m/s²")
            return g

    if option == '3':
        g = {}
        print("These are the planets")
        for k,v in gravity_planets.items():
            print(f"Planet {k} = {v}m/s²")
        print("\nThese are the moons")
        for k,v in gravity_moons.items():
            print(f"Moon {k} = {v}m/s²")
        while True:
            moonplanet = input("Please enter your moon or planet or type 'cancel' to cancel: ").strip().lower()
            if moonplanet == 'cancel' and len(g) >= 2:
                break
            elif moonplanet == 'cancel' and len(g) <2:
                print("Need at least a total of 2 (moon or planet) to cancel ")
                continue
            if moonplanet not in gravity_moons and moonplanet not in gravity_planets:
                print("Please use a moon or planet from the given list")
            if moonplanet in gravity_planets:
                g_planet = gravity_planets[moonplanet]
                g[moonplanet] = g_planet
            if moonplanet in gravity_moons:
                g_moon = gravity_moons[moonplanet]
                g[moonplanet] = g_moon
        print("\nThese are your planets and moons chosen")
        for k,v in g.items():
            print(f"{k} = {v}m/s²")
        return g

def main():
    g = gravity_change()
    speed = launch_speed()
    if isinstance(g, float):
        every_x, every_y, every_t, angle = calculate(speed,g)
        if isinstance(angle,float):
            print(f"The time of flight is: {every_t[-1]:.2f} seconds")
            print(f"Maximum height reached is {max(every_y):.2f} meters")
            print(f"Range is {max(every_x):.2f} meters")
        plot_one_world(every_x, every_y,every_t, angle, g)
    elif  isinstance(g, dict):
        space_every_x,space_every_y,space_every_t,angle = calculate(speed,g)
        plot_multi_world(angle, g, space_every_x, space_every_y, space_every_t)

main()