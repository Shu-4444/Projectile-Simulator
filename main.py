import math  # noqa: I001
from math import cos, sin,pi 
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
air_density = 1.2 #kg/m³
C_d = 0.47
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

def ask_height(angle):
    height_choice = ask_option("Height (1) or Ground (2) (Height is 0)",2,1)
    if height_choice == 1:
        height = launch_height()
    if height_choice == 2:
        height = 0.0
    ang = min(angle) if isinstance(angle, list) else angle
    while ang < 0:
        if height == 0:
            print("You must choose a height as your angle is below 0")
            height = launch_height()
            continue
        elif height > 0:
            break
    return height

def ask_option(prompt, max_number, min_number):
    while True:
        try:
            choice = int(input(prompt).strip())
            if min_number <= choice <= max_number:
                return choice
            else:
                print(f"Please input a number between {min_number} and {max_number}")
                continue
        except ValueError:
            print("Please enter a numerical value")
            continue

def ask_float(prompt, max_number, min_number):
    while True:
        try:
            choice = float(input(prompt).strip())
            if min_number < choice < max_number:
                return choice
            else:
                print(f"Please input a number between {min_number} and {max_number}")
                continue
        except ValueError:
            print("Please enter a numerical value")
            continue

def menu_option(g):
    option = ask_option("One angle (1) or multiple angle(2): ", 2, 1)
    if option == 1:
        while True:
            try:
                angle = float(input("Please enter your launch angle: "))
                if angle < -90 or angle > 90:
                    print("Please enter an angle between -90° and 90°")
                    continue
                else:
                    break
            except ValueError:
                print("Please enter a proper value")
                continue
        height = ask_height(angle)
        in_option = 0
        angles = []
        return angle, height, option, in_option, angles
    if option == 2:
        while True:
            in_option = ask_option("Own angles (1), Own angles but differ per world (2), Prefixed angles (3), Full Simulation (4): ",4,1)
            if in_option == 2 and isinstance(g, float):
                print("This is only for multi world")
                continue
            else:
                break
        if in_option == 1:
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
            height = ask_height(angle)
            angle = set(angle)
            angle = sorted(angle)
            angles = []
        if in_option == 2 and isinstance(g,dict):
            height_choice = math.floor(ask_option("Height (1) or Ground (2) (Height is 0): ",2,1))
            if height_choice == 1:
                height = launch_height()
            if height_choice == 2:
                height = 0.0
            angles = []
            for p,v in g.items():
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
                angles.append(angle)
                print(f"{p} has angles {angle}")
        if in_option == 3:
            angle = [15, 30, 45, 60, 75]
            height = ask_height(angle)
            angles = []
        if in_option == 4:
                choice = ask_option("Positive Simulation (1), Negative Simulation (2), Full Simulation (3): ",3,1)
                if choice == 1:
                    angle = list(range(90))
                    height = ask_height(angle)
                if choice == 2:
                    angle = list(range(0,-90,-1))
                    height = ask_height(angle)
                if choice == 3:
                    angle = list(range(-90,90))
                    height = ask_height(angle)
                angles = []
        return angle, height, option, in_option, angles

def drag():
    option = ask_option("Drag (only if your projectile is a sphere) (1) or no Drag (2): ",2,1)
    if option == 1:
        m = ask_float("Whats the mass of projectile (kg): ",1000,0)
        r = ask_float("Whats the radius of the projectile (m): ",1000,0)
        A = pi * (r**2)
        print(A)
        k = (air_density * C_d * A)/ (2 * m)
        print(k)
    if option == 2:
        k = 0
    return k

def simulate(speed,angle,g,height, k):
    x =[0.0]
    y = [height]
    t = [0.0]
    vx = speed * cos(math.radians(angle))
    vy = speed * sin(math.radians(angle))
    new_x, new_y, new_t = 0, height, 0
    if k == 0:
        time_of_flight = (vy + math.sqrt(vy**2 + 2 *g * height)) / g
        new_t = 0
        while True:
            new_t += dt
            if new_t < time_of_flight:
                x.append(vx * new_t)
                y.append(height + (vy*new_t) - (0.5 * g * new_t**2))
                t.append(new_t)

            else:
                break
        x.append(vx * time_of_flight)
        y.append(0.0)
        t.append(time_of_flight)
    else:
        while y[-1] >= 0:
            new_x = new_x + vx * dt
            new_y = new_y + vy * dt
            v = math.sqrt(vx**2 + vy**2)
            ax = -k * v * vx
            ay =  -k * v * vy - g
            vx += ax *dt
            vy += ay * dt
            new_t += dt
            x.append(new_x)
            y.append(new_y)
            t.append(new_t)
    return x, y, t

def calculate(speed,g,angle, height, option, in_option, angles,k):
    space_every_x, space_every_y, space_every_t = {}, {}, {}
    
    if isinstance(g,float):
        if option == 1:
            every_x, every_y, every_t = simulate(speed,angle,g,height,k)
        else:
            every_x, every_y, every_t = {}, {} , {}
            for i in angle:
                every_x[i], every_y[i], every_t[i] = simulate(speed,i,g,height,k)
        return every_x,every_y,every_t, angle

    if isinstance(g,dict):
        if option == 1:
            for p,v in g.items():
                space_every_x[p], space_every_y[p], space_every_t[p] = simulate(speed,angle,v,height,k)
        else:
            if in_option == 2:
                for (p,v), angle in zip(g.items(), angles):
                    every_x, every_y, every_t ={},{},{}
                    for i in angle:
                        every_x[i], every_y[i], every_t[i]= simulate(speed,i,v,height,k)
                    space_every_x[p], space_every_y[p], space_every_t[p] = every_x, every_y, every_t
            else:
                for p,v in g.items():
                    every_x, every_y, every_t ={},{},{}
                    for i in angle:
                        every_x[i], every_y[i], every_t[i]= simulate(speed,i,v,height,k)
                    space_every_x[p], space_every_y[p], space_every_t[p] = every_x, every_y, every_t
        return space_every_x, space_every_y, space_every_t, angle

def graphing_height(graph,p):
    graph.grid(True, linestyle = '-', alpha = 0.6, )
    graph.set_xlim(left=0)
    graph.set_ylim(bottom=0)
    graph.set_xlabel("Distance (m)")
    graph.set_ylabel("Height (m)")
    if p:
        graph.set_title(f"Height over distance graph for {p}")
    else:
        graph.set_title("Height over distance graph")
    graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
    graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
    mplcursors.cursor(hover =True)

def graphing_range(graph,p):
    graph.grid(True, linestyle = '-', alpha = 0.6, )
    graph.set_ylim(bottom=0)
    graph.set_xlabel("Angle (°)")
    graph.set_ylabel("Range (m)")
    if p:
        graph.set_title(f"Range over angle graph for {p}")
    else:
        graph.set_title("Range over angle graph")
    graph.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
    graph.yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
    mplcursors.cursor(hover =True)

def save_file(Main_Folder,File_folder,file_name):
    output_dir = Path(f'{str(Main_Folder)}/{str(File_folder)}')
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir / str(file_name)
    plt.savefig(file_path) 

def plot_one_world(every_x, every_y,every_t, angle, g):
    option = ask_option("Height over distance (1), Range over angle(2): ",2,1)

    if isinstance(g, float):

        if option == 1:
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
                p = ''
                graphing_height(graph,p)
                save_file('ALL_PROJECTILE_PATHS','projectile_paths_big','projectile_paths_big.png')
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
                p = ''
                graphing_height(graph,p)
                graph.legend()
                save_file('ALL_PROJECTILE_PATHS','projectile_paths_small','projectile_paths_small.png')   
                plt.show()

            if isinstance(angle, float):
                fig, graph = plt.subplots()
                graph.plot( every_x, every_y, linewidth = 1)
                p = ''
                graphing_height(graph,p)  
                save_file('ALL_PROJECTILE_PATHS','projectile_path','Projectile_path.png') 
                plt.show()

        if option == 2:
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
                max_x_angle = max(every_x, key = lambda a: max(every_x[a]))
                print(f"The line of angle {max_x_angle}° has the furthest range of {max_range:.2f}m")
                p = ''
                graphing_range(graph,p)
                save_file('ALL_RANGE_ANGLE_GRAPHS','range_angle_big','range_angle_big.png')   
                plt.show()

            elif isinstance(angle,list):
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
                max_range = max(ranges)
                graph.plot(angles, ranges, linewidth = 1,)
                p = ''
                graphing_range(graph,p)
                save_file('ALL_RANGE_ANGLE_GRAPHS','range_angle_small','range_angle_small.png')
                plt.show()

            if isinstance(angle, float):
                print("This graph only works for more than one angle")
                return

def plot_multi_world(angle, g, space_every_x, space_every_y, space_every_t):
    option = ask_option("Height over distance (1) and range over angle(2) : ",2,1)

    if isinstance(g, dict):

        if option == 1:
            in_option = ask_option("Separate graphs (1) or one graph (2): ",2,1)

            if in_option == 1:

                if isinstance(angle, list) and len(angle) <= 0:
                    return

                if isinstance(angle, list) and len(angle) > 10:
                    for p in space_every_x:
                        every_x ,every_y,every_t = space_every_x[p], space_every_y[p], space_every_t[p]
                        world = str(p)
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
                        graphing_height(graph,p)                        
                        save_file('ALL_PROJECTILE_PATHS','projectile_paths_big',f'projectile_paths_big{p}.png')
                    plt.show()

                elif isinstance(angle, list):
                    for p in space_every_x:
                        every_x ,every_y,every_t = space_every_x[p], space_every_y[p], space_every_t[p]
                        world = str(p)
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
                        graphing_height(graph,p)
                        graph.legend()    
                        save_file('ALL_PROJECTILE_PATHS','projectile_paths_small',f'projectile_paths_small_{p}.png')
                    plt.show()

                if isinstance(angle, float):
                    for p in space_every_x:
                        every_x ,every_y,every_t = space_every_x[p], space_every_y[p], space_every_t[p]
                        world = str(p)
                        fig, graph = plt.subplots()  
                        graph.plot( every_x, every_y, linewidth = 1)
                        graphing_height(graph,p)
                        save_file('ALL_PROJECTILE_PATHS','projectile_path',f"projectile_path_{p}.png")   
                    plt.show()

            if in_option == 2:

                if isinstance(angle, list) and len(angle) <= 0:
                    return

                if isinstance(angle, list) and len(angle) > 10:
                    print("Currently this is only for one angle choice.")
                    return

                elif isinstance(angle, list):
                    print("Currently this is only for only one angle choice")
                    return

                if isinstance(angle, float):
                    fig, graph = plt.subplots()
                    name = ''
                    for p in space_every_x:
                        every_x ,every_y,every_t = space_every_x[p], space_every_y[p], space_every_t[p]
                        world = str(p)
                        name += '_' + world
                        graph.plot( every_x, every_y,label = f"{world}" ,linewidth = 1)
                    graphing_height(graph,name)
                    graph.legend() 
                    save_file('ALL_PROJECTILE_PATHS','projectile_path', f"projectile_path_{name}.png")   
                    plt.show()

        if option == 2:
            in_option = ask_option("Separate graph (1) or together graph (2) : ",2,1)

            if in_option == 1:

                if isinstance(angle, list) and len(angle) <= 0:
                    return

                if isinstance(angle, list) and len(angle) > 10:
                    for p in space_every_x:
                        every_x ,every_y,every_t = space_every_x[p], space_every_y[p], space_every_t[p]
                        world = str(p)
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
                        graphing_range(graph,p)
                        save_file('ALL_RANGE_ANGLE_GRAPHS','range_angle_big',f'range_angle_big_{p}.png')    
                    plt.show()

                elif isinstance(angle,list):
                    for p in space_every_x:
                        every_x ,every_y,every_t = space_every_x[p], space_every_y[p], space_every_t[p]
                        world = str(p)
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
                        graphing_range(graph,p)
                        save_file('ALL_RANGE_ANGLE_GRAPHS','range_angle_small',f'range_angle_small_{p}.png')    
                    plt.show()

                if isinstance(angle, float):
                    print("This graph only works for more than one angle")
                    return

            if in_option == 2:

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
    option = ask_option("Compare planets (1) or compare moons (2) or compare moons and planets (3): ",3,1)

    if option == 1:
        in_option = ask_option('One planet (1) or multiple planets (2): ',2,1)

        if in_option == 1:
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

        if in_option == 2:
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

    if option == 2:
        in_option = ask_option("One moon (1) or multiple moons (2):",2,1)

        if in_option == 1:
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

        if in_option == 2:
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

    if option == 3:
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
    k = drag()
    angle, height, option, in_option, angles = menu_option(g)
    speed = launch_speed()
    if isinstance(g, float):
        every_x, every_y, every_t, angle = calculate(speed,g,angle, height, option, in_option, angles,k)
        if isinstance(angle,float):
            print(f"The time of flight is: {every_t[-1]:.2f} seconds")
            print(f"Maximum height reached is {max(every_y):.2f} meters")
            print(f"Range is {max(every_x):.2f} meters")
        plot_one_world(every_x, every_y,every_t, angle, g)
    elif  isinstance(g, dict):
        space_every_x,space_every_y,space_every_t,angle = calculate(speed,g,angle, height, option, in_option, angles,k)
        plot_multi_world(angle, g, space_every_x, space_every_y, space_every_t)

if __name__ == '__main__':
    main()
