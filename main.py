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
gravities = {   #gravity is meters per second squared
    'mercury' : 3.70,
    'venus' : 8.87,
    'earth' : 9.81,
    'mars' : 3.71,
    'jupiter' : 24.79, 
    'saturn' : 10.44,
    'uranus' : 8.69 ,
    'neptune' : 11.15,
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
radius = {
    'mercury' :2439700.0,
    'venus' : 6051800.0,
    'earth' : 6371000.0,
    'mars' : 3389500.0,
    'jupiter' : 69911000.0, 
    'saturn' : 58232000.0,
    'uranus' :  25362000.0,
    'neptune' : 24622000.0,
    'io' : 1821600.0,
    'moon' : 1737400.0,
    'ganymede': 2634100.0,
    'titan' : 2574700.0,
    'europa' :1560800.0,
    'callisto' : 2410300.0,
    'triton' : 1353400.0,
    'enceladus' : 252100.0,
    'phobos' : 11267.0
}
air_densities = {
    'mercury' : (5 * 10 **-15),
    'venus' : 65,
    'earth' : 1.225,
    'mars' : 0.020,
    'jupiter' : 0.16,
    'saturn' : 0.19,
    'uranus' : 0.42,
    'neptune' : 0.45,
    'io' : 10**-8,
    'moon' : 10**-15,
    'ganymede' : 10**-12,
    'titan': 5.3,
    'europa' : 10**-12,
    'callisto' : 10 **-11,
    'triton' : 10**-4,
    'enceladus' :   10**-11,
    'phobos' : 0
}
scale_heights = {
    'mercury' : 0,
    'venus' : 15.9,
    'earth' : 8.5,
    'mars' : 11.1,
    'jupiter' : 27.0,
    'saturn' : 59.5,
    'uranus' : 27.7,
    'neptune' :19.7,
    'io' : 10,
    'moon' : 0,
    'ganymede' : 22,
    'titan': 21,
    'europa' : 21,
    'callisto' : 23,
    'triton' : 8,
    'enceladus' : 0,
    'phobos' : 0
}
gas_giants = ['jupiter','saturn','neptune','uranus']
MAX_SPEED = 1000
dt = 0.01
presets = {
    1 : {'name' : "Basketball", "mass" : 0.624, "diameter" : 0.239, "C_d" :0.50 },#NBA
    2 :  {'name' : "Football", "mass" :0.450 , "diameter" :0.22 , "C_d" : 0.25 },#IFAB
    3 : {'name' : "Ping Pong Ball", "mass" :0.0027 , "diameter" : 0.04, "C_d" :0.50 },
    4 : {'name' : "Golf Ball", "mass" : 0.04593 , "diameter" : 0.04267, "C_d" : 0.35},
    5: {'name' : "Shot Put", "mass" :7.26 , "diameter" : 0.130, "C_d" : 0.40 }
}
MAX_TIME = 10000
# defs
def launch_speed(V_e):
    while True:
        try:
            sus_world = []
            speed = float(input("What is the launch speed (meters per second): "))
            if speed <= 0 or speed > MAX_SPEED:
                print("Please enter a proper speed (above 0 and up to 1000)")
                continue
            if isinstance(V_e,dict):
                for p,v in V_e.items():
                    if speed >= v:
                        sus_world.append(p)
            if speed >= (min(V_e.values()) if isinstance(V_e,dict) else V_e):
                if sus_world:
                    print(f"These worlds have a escape velocity lower than your speed. {sus_world}")
                option = ask_option("Launch speed more than escape speed. Keep (1) or Change(2): ",2,1)
                if option == 1:
                    return speed
                if option == 2:
                    continue
            return speed
        except ValueError:
            print("Please enter a numerical value")
            continue

def launch_height():
    while True:
        try:
            height = float(input("Enter your launch height (m): ").strip())
            if 0 < height <= 1000:
                break
            else:
                print("Please enter a value above 0 and up to a 1000")
                continue
        except ValueError:
            print("Please enter a proper numerical value")
    return height

def ask_height(angle):
    height_choice = ask_option("Height (1) or Ground (2) (Height is 0): ",2,1)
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

def ask_wind():
    wind_speed = ask_float("What is the wind speed, Negative meaning headwind and positive meaning tailwind: ",50,-50)
    return wind_speed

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

def drag_examples():    
    drag_coefficients = [ #From online sources an ai
        # --- Basic 3D Shapes (Subcritical/Standard Reynolds Numbers) ---
        {"name": "Streamlined body (teardrop)", "category": "Basic 3D Shapes", "cd": 0.04},
        {"name": "Half-sphere (round side facing flow)", "category": "Basic 3D Shapes", "cd": 0.42},
        {"name": "Sphere (smooth)", "category": "Basic 3D Shapes", "cd": 0.47},
        {"name": "Cone (point facing flow, 60° angle)", "category": "Basic 3D Shapes", "cd": 0.50},
        {"name": "Short cylinder (length = diameter, side-on)", "category": "Basic 3D Shapes", "cd": 0.82},
        {"name": "Cube (flat face facing flow)", "category": "Basic 3D Shapes", "cd": 1.05},
        {"name": "Cube (angled/edge facing flow)", "category": "Basic 3D Shapes", "cd": 0.80},
        {"name": "Long cylinder (side-on)", "category": "Basic 3D Shapes", "cd": 1.17},
        {"name": "Flat circular disk (perpendicular to flow)", "category": "Basic 3D Shapes", "cd": 1.17},
        {"name": "Half-sphere (hollow cup facing flow)", "category": "Basic 3D Shapes", "cd": 1.42},

        # --- Sports & Balls ---
        {"name": "Golf ball (dimpled)", "category": "Sports & Balls", "cd": 0.25},
        {"name": "Baseball", "category": "Sports & Balls", "cd": 0.30},
        {"name": "Soccer ball (football)", "category": "Sports & Balls", "cd": 0.25},
        {"name": "Tennis ball", "category": "Sports & Balls", "cd": 0.55},
        {"name": "Basketball", "category": "Sports & Balls", "cd": 0.50},
        {"name": "American football (point-first)", "category": "Sports & Balls", "cd": 0.06},
        {"name": "Shuttlecock (badminton)", "category": "Sports & Balls", "cd": 0.60},

        # --- Road Vehicles ---
        {"name": "Modern aerodynamic EV / hypercar", "category": "Road Vehicles", "cd": 0.20},
        {"name": "Modern sedan (average)", "category": "Road Vehicles", "cd": 0.28},
        {"name": "Sports car", "category": "Road Vehicles", "cd": 0.30},
        {"name": "Compact hatchback / SUV", "category": "Road Vehicles", "cd": 0.35},
        {"name": "Pickup truck", "category": "Road Vehicles", "cd": 0.45},
        {"name": "Formula 1 car (high downforce setup)", "category": "Road Vehicles", "cd": 0.90},
        {"name": "Semi-trailer truck (unfaired)", "category": "Road Vehicles", "cd": 0.80},
        {"name": "Semi-trailer truck (with aero fairings)", "category": "Road Vehicles", "cd": 0.60},
        {"name": "City bus", "category": "Road Vehicles", "cd": 0.65},
        {"name": "Motorcycle with rider (upright)", "category": "Road Vehicles", "cd": 0.70},
        {"name": "Motorcycle with rider (tucked)", "category": "Road Vehicles", "cd": 0.50},

        # --- Aircraft & Aerospace ---
        {"name": "Sailplane / glider", "category": "Aircraft & Aerospace", "cd": 0.01},
        {"name": "Subsonic commercial airliner", "category": "Aircraft & Aerospace", "cd": 0.024},
        {"name": "Supersonic fighter jet (subsonic cruise)", "category": "Aircraft & Aerospace", "cd": 0.02},
        {"name": "Light propeller aircraft (e.g., Cessna 172)", "category": "Aircraft & Aerospace", "cd": 0.03},
        {"name": "Apollo command module (re-entry)", "category": "Aircraft & Aerospace", "cd": 1.25},

        # --- Humans, Cyclists & Parachutes ---
        {"name": "Cyclist (aerodynamic time-trial tuck)", "category": "Humans & Parachutes", "cd": 0.70},
        {"name": "Cyclist (upright commuter)", "category": "Humans & Parachutes", "cd": 1.10},
        {"name": "Human standing upright", "category": "Humans & Parachutes", "cd": 1.15},
        {"name": "Skydiver (belly-to-earth / freefall)", "category": "Humans & Parachutes", "cd": 1.00},
        {"name": "Skydiver (head-down dive)", "category": "Humans & Parachutes", "cd": 0.70},
        {"name": "Round parachute", "category": "Humans & Parachutes", "cd": 1.75},

        # --- Buildings & Structures ---
        {"name": "Empire State Building (general skyscraper)", "category": "Buildings & Structures", "cd": 1.40},
        {"name": "Eiffel Tower (open truss structure)", "category": "Buildings & Structures", "cd": 1.90},
        {"name": "Flat rectangular sign / billboard", "category": "Buildings & Structures", "cd": 1.20}
    ]
    categories = ['Basic 3D Shapes','Sports & Balls','Road Vehicles','Aircraft & Aerospace','Humans & Parachutes','Buildings & Structures']
    print('1) Basic 3D Shapes')
    print('2) Sports and balls')
    print('3) Road Vehicles')
    print('4) Aircraft & Aerospace')
    print('5) Humans & Parachute')
    print('6) Buildings and Structures')
    option = ask_option("Please choose which category do you want to pick your drag coefficient: ",6,1)
    selected_cat =categories[option-1]
    stuff = [item for item in drag_coefficients if item['category'] == selected_cat]
    print(f"You selected Category = {selected_cat}")
    for item in stuff:
        print(f"{item['name']} has C_d = {item['cd']}")
    C_d = ask_float("What is the drag coefficient: ",1.91, 0.009)
    return C_d

def drag(g, air_density, R, height):
    option = ask_option("Drag (1) or no Drag (2): ",2,1)
    if option == 1:
        print("Select an object")
        for key, obj in presets.items():
            print(f"{key} : {obj['name']}")
        print(f"{len(presets)+1} :  Custom object")
        choice = ask_option("Select a number: ",(len(presets)+1),1)
        if choice <= len(presets) :
            selected = presets[choice]
            name = selected ['name']
            m = selected['mass']
            r = selected['diameter']/2
            C_d = selected['C_d']
            print(f"You selected {name}")
        else:
            in_option = ask_option("Your own drag coefficient (1), Sphere (2), A list of some common drag coefficients (3): ",3,1)
            if in_option == 1:
                C_d = ask_float("Whats your drag coefficient: ",2, 0.005)
            if in_option == 2:
                C_d = 0.47
            if in_option == 3:
                C_d = drag_examples()
            m = ask_float("Whats the mass of projectile (kg): ",1000,0)
            r = ask_float("Whats the radius of the projectile (m): ",1000,0)
        A = pi * (r**2)
        if isinstance(g,float): ## One world
            k = (air_density * C_d * A)/ (2 * m)
            if k == 0:
                print("No terminal  velocity in phobos")
            else:
                v_t = math.sqrt(g/k)
                print(f"Terminal velocity is {v_t:.2f}m/s")
            if R == 0:
                print("Unable to calculate escape velocity.")
                V_e = 'nil'
            else:
                escape_v = math.sqrt(2* g * R**2/(height + R))
                print(f"Escape velocity is {escape_v:.2f}m/s")
                V_e = escape_v
        elif isinstance(g,dict): ## Multi world
            k ={}
            V_e = {}
            for p,i in g.items():
                air_density = air_densities[p]
                ks = (air_density * C_d * A)/ (2 * m)
                k[p] = ks
                Rs = R[p]
                if ks ==0:
                    print("No terminal  velocity in phobos")
                else:
                    v_t = math.sqrt(i/ks)
                    print(f"{p} : Terminal velocity is {v_t:.2f}m/s")
                r = height + R[p]
                if R[p] == 0:
                    print("Unable to calculate escape velocity")
                    escape_v = 'nil'
                else:
                    escape_v = math.sqrt((2 * i * Rs**2)/r)
                    print(f"{p} : Escape velocity is {escape_v:.2f}m/s")
                V_e[p] = escape_v
    if option == 2:
        k = 0
        if isinstance(g,float):
            if R == 0:
                print("Unable to calculate escape velocity.")
                V_e = 'nil'
            else:
                escape_v = math.sqrt(2* g * R**2 /(height+ R))
                print(f"Escape velocity is {escape_v:.2f}m/s")
                V_e = escape_v
        elif isinstance(g,dict):
            V_e = {}
            for p, i in g.items():
                r = height + R[p]
                Rs = R[p]
                if R[p] == 0:
                    print("Unable to calculate escape velocity")
                    escape_v = 'nil'
                else:
                    escape_v = math.sqrt((2 * i * Rs**2)/ r)
                    print(f"{p} : Escape velocity is {escape_v:.2f}m/s")
                V_e[p] = escape_v
            
    return k, V_e

def ask_euler():
    option = ask_option("Euler (less accurate but faster) (1) or RK4 (more accurate but slower only if there is drag present) (2): ",2,1)
    if option == 1:
        euler = True
    if option == 2:
        euler = False
    return euler

def simulate(speed,angle,g,height, k,H=0,euler= False,step=dt,wind_speed=0, R = 0, V_e = 0):
    x =[0.0]
    y = [height]
    t = [0.0]
    count = 0
    status = 'landed'
    vx = speed * cos(math.radians(angle))
    vy = speed * sin(math.radians(angle)) 
    new_x, new_y, new_t = 0, height, 0
    def get_derivatives(current_y,current_vx,current_vy):
        if k == 0 or H ==0:
            current_k = k
        else:
            current_k = k * math.exp(-max(0.0,current_y) / (H*1000))
        if R != 0 :
            G =  g * (R/(current_y+R))**2
            escape_v = math.sqrt(2* G * R**2 /(current_y+ R))
        else:
            G = g
        velocity = math.sqrt((current_vx-wind_speed)**2 + current_vy**2)
        ax = -current_k * v * (current_vx-wind_speed)
        ay =  -current_k * v * current_vy - G
        return current_vx, current_vy, ax,ay, velocity, escape_v
    if k == 0 and euler==False and R == 0:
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
            if euler:
                dx, dy, ax, ay, v, ve = get_derivatives(new_y, vx, vy)
                new_x += dx * step
                new_y += dy * step
                vx += ax *step
                vy += ay * step
            else:
                dx1, dy1, ax1, ay1,v1, ve1 = get_derivatives(new_y,vx,vy)
                dx2,dy2,ax2,ay2,v2, ve2 = get_derivatives(new_y + step*0.5*dy1,vx + step*0.5*ax1, vy + step*0.5*ay1)
                dx3,dy3,ax3,ay3,v3, ve3 = get_derivatives(new_y + step*0.5*dy2,vx + step*0.5*ax2, vy + step*0.5*ay2)
                dx4,dy4,ax4,ay4,v4, ve4 = get_derivatives(new_y + step*dy3,vx + step*ax3, vy + step*ay3)

                new_x += (step/6.0) * (dx1 + dx2*2 + dx3*2 + dx4)
                new_y += (step/6.0) * (dy1 + dy2*2 + dy3*2 + dy4)
                vx += (step/6.0) * (ax1 + ax2*2 + ax3*2 + ax4)
                vy += (step/6.0) * (ay1 + ay2*2 + ay3*2 + ay4)
                v = (step/6.0) * (v1 + v2*2 + v3*2 + v4)
                ve = (step/6.0) * (ve1 + ve2*2 + ve3*2 + ve4)
            new_t += step
            x.append(new_x)
            y.append(new_y)
            t.append(new_t)
            if v > ve:
                count += 1
            if count>= 100:
                status = 'escaped'
            if status == 'escaped':
                break
            if new_t > MAX_TIME:
                print("Simulation has stopped counting after 10000s")
                status = 'timeout'
                break
        if y[-1] <= 0:
            x1, x2, y1, y2, t1, t2 = x[-1], x[-2], y[-1], y[-2], t[-1], t[-2]
            fraction = y1 / (y1 - y2)
            landing = x1 + fraction * (x2 - x1)
            timing = t1 + fraction * (t2 - t1)
            x[-1] = landing
            y[-1] = 0.0
            t[-1] = timing
    return x, y, t, status

def calculate(speed,g,angle, height, option, in_option, angles,k,euler, H, wind_speed,R, V_e):
    space_every_x, space_every_y, space_every_t, space_every_status = {}, {}, {}, {}
    
    if isinstance(g,float):
        if option == 1:
            every_x, every_y, every_t, every_status = simulate(speed,angle,g,height,k,H,euler,step=dt,wind_speed=wind_speed,R=R, V_e=V_e)
        else:
            every_x, every_y, every_t, every_status = {}, {} , {}, {}
            for i in angle:
                every_x[i], every_y[i], every_t[i], every_status[i] = simulate(speed,i,g,height,k,H,euler,step=dt,wind_speed=wind_speed,R=R, V_e=V_e)
                
        return every_x,every_y,every_t, every_status,angle

    if isinstance(g,dict):
        if option == 1:
            for p,v in g.items():
                h = H[p]
                r = R[p]
                world_k = k[p] if isinstance(k, dict) else k
                space_every_x[p], space_every_y[p], space_every_t[p], space_every_status[p] = simulate(speed,angle,v,height,world_k,h,euler,step=dt,wind_speed=wind_speed,R=r)
        else:
            if in_option == 2:
                for (p,v), angle in zip(g.items(), angles):
                    h = H[p]
                    r = R[p]
                    world_k = k[p] if isinstance(k, dict) else k
                    every_x, every_y, every_t, every_status ={},{},{},{}
                    for i in angle:
                        every_x[i], every_y[i], every_t[i],every_status[i]= simulate(speed,i,v,height,world_k,h,euler,step=dt,wind_speed=wind_speed,R=r)
                    space_every_x[p], space_every_y[p], space_every_t[p],space_every_status[p] = every_x, every_y, every_t,every_status
            else:
                for p,v in g.items():
                    h = H[p]
                    r = R[p]
                    world_k = k[p] if isinstance(k, dict) else k
                    every_x, every_y, every_t,every_status ={},{},{},{}
                    for i in angle:
                        every_x[i], every_y[i], every_t[i],every_status[i]= simulate(speed,i,v,height,world_k,h,euler,step=dt,wind_speed=wind_speed,R=r)
                    space_every_x[p], space_every_y[p], space_every_t[p],space_every_status[p] = every_x, every_y, every_t, every_status
        return space_every_x, space_every_y, space_every_t,space_every_status, angle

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

def plot_one_world(every_x, every_y,every_t, angle, g, every_status):
    option = ask_option("Height over distance (1), Range over angle(2): ",2,1)

    if isinstance(g, float):

        if option == 1:
            if isinstance(angle, list) and len(angle) <= 0:
                return

            if isinstance(angle, list) and len(angle) > 10:
                if ('escaped' or 'timeout') in every_status.values():
                    fig, graph = plt.subplots()
                    overall_max_x = 0
                    overall_max_y = 0
                    overall_max_t = 0
                    for i,(a, x_values) in enumerate(every_x.items()):
                        y_values = every_y.get(a)
                        t_values = every_t.get(a)
                        if y_values is not None:
                            graph.plot(x_values, y_values , linewidth = 1,)
                    print("The object has escaped the world")
                    p = ''
                    graphing_height(graph,p)
                    save_file('ALL_PROJECTILE_PATHS','projectile_paths_big','projectile_paths_big.png')
                    plt.show()
                else:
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

def plot_multi_world(angle, g, space_every_x, space_every_y, space_every_t,space_every_status):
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

def worlds():
    option = ask_option("One world (1) or multiple (2): ",2,1)

    if option == 1:
        print("These are the worlds")
        for k, v in gravities.items():
            print(f"{k} = {v}m/s²")
        while True:
            world = input("Choose your world: ").strip().lower()
            if world.isalpha() == False:
                print("Please type a proper word.")
                continue
            if world not in gravities:
                print("Please choose a world")
                continue
            if world in gravities:
                break
        if world in gas_giants:
            print(f"You have chosen {world} which is a gas giant and hence no solid ground surface. An imaginary surface will be used and it has 1 bar pressure level")
        else:
            print(f"You have chosen {world}")
        g = gravities[world]
        air_density = air_densities[world]
        H = scale_heights[world]
        R = radius[world]
        return g , air_density, H, R
    if option == 2:
        g, air_density, H, R = {},{},{},{} 
        print("These are the worlds")
        for k, v in gravities.items():
            print(f"Planet {k} = {v}m/s²")
        while True:
            try:
                world = str(input("Please enter the world you wish to add or type 'cancel' to cancel: ")).strip().lower()
                if world == 'cancel' and len(g) >= 2:
                    break
                elif world == 'cancel' and len(g) < 2:
                    print("Please enter 2 or more worlds to cancel")
                    continue
                if world not in gravities:
                    print("There is no such planet in the files. Please use the provided worlds")
                    continue
                g_world = gravities[world]
                g[world] = g_world
                air_density_world = air_densities[world]
                air_density[world] = air_density_world
                H_world = scale_heights[world]
                H[world] = H_world
                R_world = radius[world]
                R[world] = R_world

            except ValueError:
                print("Please type a world")
                continue
        print("These are your worlds")
        for p,v in g.items():
            value = air_densities[p]
            r = R[p]
            if p in gas_giants:
                print(f"{p} : Gravity = {v}m/s², air density = {value}kg/m³ , radius = {r}m. Since it is also a gas giant and has no surface, simulation will use an imaginary surface with a 1 bar pressure level")
            else:
                print(f"{p} : Gravity = {v}m/s², air density = {value}kg/m³, radius = {r}m")
        return g, air_density, H, R 

def main():
    g, air_density, H, R = worlds()
    angle, height, option, in_option, angles = menu_option(g)
    k, V_e = drag(g, air_density, R, height)
    speed = launch_speed(V_e)
    if k != 0 and (not isinstance(k,dict) or any(v != 0 for v in k.values())):
        wind_speed = ask_wind()
    else:
        wind_speed = 0
    euler = ask_euler()
    if isinstance(g, float):
        every_x, every_y, every_t, every_status,angle = calculate(speed,g,angle, height, option, in_option, angles,k,euler, H, wind_speed, R, V_e)
        if isinstance(angle,float):
            print(f"The time of flight is: {every_t[-1]:.2f} seconds")
            print(f"Maximum height reached is {max(every_y):.2f} meters")
            if every_status == 'escaped' or every_status == 'timeout':
                print("NO range object has escaped the world")
            else:
                print(f"Range is {max(every_x):.2f} meters")
        plot_one_world(every_x, every_y,every_t, angle, g, every_status)
    elif  isinstance(g, dict):
        space_every_x,space_every_y,space_every_t,space_every_status,angle = calculate(speed,g,angle, height, option, in_option, angles,k,euler, H, wind_speed, R, V_e)
        plot_multi_world(angle, g, space_every_x, space_every_y, space_every_t, space_every_status)

if __name__ == '__main__':
    main()
