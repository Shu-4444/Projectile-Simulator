import math  # noqa: I001
from math import cos, sin
import matplotlib
matplotlib.use('QtAgg')
import matplotlib.pyplot as plt  # noqa: I001
from matplotlib import ticker
import mplcursors

plt.style.use(["dark_background", "fast"])


#variable
gravity_planets = {   #gravity is meters per second squared
    'mercury' : 3.70,
    'venus' : 8.87,
    'earth' : 9.81,
    'mars' : 3.71,
    'jupiter' : 24.79, 
    'saturn' : 10.44,
    'uranus' : 8.87,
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

    if option == '1':
        while True:
            try:
                angle = float(input("What is launch angle (in degrees): "))
                if angle < 0 or angle > 90:
                    print("Please enter a proper angle (between 0 to 90 degrees)")
                    continue
                break
            except ValueError:
                print("Please enter a proper numerical value")
                continue
        every_x =[0.0]
        every_y = [0.0]
        every_t = [0.0]

        horizontal_speed = speed * cos(math.radians(angle))
        vertical_speed = speed * sin(math.radians(angle))
        time_of_flight = 2 * vertical_speed / g

        t = 0
        x = 0
        y = 0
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
        return every_x,every_y,every_t, angle

    if option == '2':
        while True:
            option = input("Do you wish to use your own angles (type '1') or prefixed angles (type '2') or a full simulation(angles 1 to 89) (type '3'): ").strip()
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
                    if ang < 0 or ang > 90:
                        print("Please enter a proper angle (between 0 to 90 degrees)")
                        continue
                    angle.append(ang)
                except ValueError:
                    print("Please enter a proper numerical value")
                    continue
            angle = set(angle)
            angle = sorted(angle)
            every_x ={}
            every_y = {}
            every_t = {}
            for i in angle:
            
                horizontal_speed = speed * cos(math.radians(i))
                vertical_speed = speed * sin(math.radians(i))
                time_of_flight = 2 * vertical_speed / g


                x = [0.0]
                y = [0.0]
                t = [0.0]
                pt = 0
                px = 0
                py = 0
                while True:
                    new_t = pt + dt
                    if new_t < time_of_flight:
                        px += horizontal_speed * dt
                        vertical_speed -= g * dt
                        py += vertical_speed*dt
                        pt = new_t
                        x.append(px)
                        y.append(py)
                        t.append(pt)
                    else:
                        break
                every_x[i] = x
                every_y[i] = y
                every_t[i] = t
            return every_x,every_y,every_t, angle

        if option == '2':
            every_x ={}
            every_y = {}
            every_t = {}
            angle = [15,30,45,60,75]
            for i in angle:
            
                horizontal_speed = speed * cos(math.radians(i))
                vertical_speed = speed * sin(math.radians(i))
                time_of_flight = 2 * vertical_speed / g


                x = [0.0]
                y = [0.0]
                t = [0.0]
                pt = 0
                px = 0
                py = 0
                while True:
                    new_t = pt + dt
                    if new_t < time_of_flight:
                        px += horizontal_speed * dt
                        vertical_speed -= g * dt
                        py += vertical_speed*dt
                        pt = new_t
                        x.append(px)
                        y.append(py)
                        t.append(pt)
                    else:
                        break
                every_x[i] = x
                every_y[i] = y
                every_t[i] = t
            return every_x,every_y,every_t, angle

        if option == '3':
            angle = []
            i = 1
            while i < 90:
                angle.append(i)
                i += 1
            every_x = {}
            every_y = {}
            every_t = {}
            for i in angle:
        
                horizontal_speed = speed * cos(math.radians(i))
                vertical_speed = speed * sin(math.radians(i))
                time_of_flight = 2 * vertical_speed / g


                x = [0.0]
                y = [0.0]
                t = [0.0]
                pt = 0
                px = 0
                py = 0
                while True:
                    new_t = pt + dt
                    if new_t < time_of_flight:
                        px += horizontal_speed * dt
                        vertical_speed -= g * dt
                        py += vertical_speed*dt
                        pt = new_t
                        x.append(px)
                        y.append(py)
                        t.append(pt)
                    else:
                        break
                every_x[i] = x
                every_y[i] = y
                every_t[i] = t
            return every_x,every_y,every_t, angle

def plot(every_x, every_y,every_t, angle):
    while True:
        option = input("Do you want a height over distance graph (type '1') or range over angle graph (type '2'): ").strip()
        if option.isnumeric() == False:
            print("Please enter a numerical value")
            continue
        if int(option) < 1 or int(option) > 2:
            print("Please choose a number between 1 and 2")
        if int(option) >= 1 and int(option) <= 2:
            break
    if option == '1':
        if isinstance(angle, list) and len(angle) <= 0:
            return
        
        if isinstance(angle, list) and len(angle) > 10:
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
            plt.savefig('Projectile_path.png')    
            plt.show()

        elif isinstance(angle, list):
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
            plt.savefig('Projectile_path.png')    
            plt.show()

        if isinstance(angle, float):
            fig, graph = plt.subplots()  # noqa: RUF059
            graph.plot( every_x, every_y, linewidth = 1)
            graph.grid(True, linestyle = '-', alpha = 0.6, )
            graph.set_xlim(left=0)
            graph.set_ylim(bottom=0)
            graph.set_xlabel("Distance (m)")
            graph.set_ylabel("Height (m)")
            graph.set_title("Height over distance graph")
            max_x, max_y = max(every_x), max(every_y)
            graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
            graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
            mplcursors.cursor(hover =True)
            plt.savefig('Projectile_path.png')    
            plt.show()

    if option == '2':
        if isinstance(angle, list) and len(angle) <= 0:
            return

        if isinstance(angle, list) and len(angle) > 10:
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
            max_angle = max(angles)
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
            plt.savefig('Range_angle.png')    
            plt.show()

        elif isinstance(angle,list):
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
            max_angle = max(angles)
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
            plt.savefig('Projectile_path.png')    
            plt.show()

        if isinstance(angle, float):
            print("This graph only works for more than one angle")
            return

def main():
    while True:
        option = input("Which gravitational force do you want to use (planets or moons): ").strip().lower()
        if option.isalpha() == False:
            print("Please type a proper word.")
            continue
        if option != 'moons' and option != 'planets':
            print("Please choose between moons or planets")
            continue
        if option == 'moons' or option == 'planets':
            break
    if option == 'planets':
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
    if option == 'moons':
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

    speed = launch_speed()
    every_x, every_y, every_t, angle = calculate(speed,g)
    if isinstance(angle,float):
        print(f"The time of flight is: {every_t[-1]:.2f} seconds")
        print(f"Maximum height reached is {max(every_y):.2f} meters")
        print(f"Range is {max(every_x):.2f} meters")
    plot(every_x,every_y,every_t,angle)

main()