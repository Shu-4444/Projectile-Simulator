# Devlog

## Ideas for later
 - maybe using numpy
 - technique called blitting and using bisect for the math
 - ok its hard to tell what line is what so im considering of using some sort of highlight function which can help see which angles are better that the others
 - i also want users to add more than one angle if they want to compare the angles  
 - thinking of adding air resistance which affects drag using shape and weight and smoothness
 - need to make calculations faster and capable of handling millions of calculations
 - need to add multi angle world comparison , highlight function will help a lot with this

## 30 Nov 2026
 - Stage 1 - 3 done and stage 4 partially done
 - ~ 5 hours
 - Basic math and fundamentals have been created for the program
 - Used functions and lists to make a more accurate range, time and height
 - Realized the way you return a function corresponds on how you use it
 - Smaller dt means more accurate time values however it takes longer to calculate; need to find a way to solve that. run time grows in proportion to 1/dt
 - Problem with smaller dt is it it way too hard and long to calculate everything.
 - Added a graph
 - Graph took way to long to load is hard to read
 - Imported mplcursors and pyqt6
 - Found them online but code is still ver slow and ui is hard to use
 - Thinking of using numpy but no clue how to use, will research on it later
 - graph is now easier to see with dark background which is easier to see still slow in loading though
 - The graph is also saved and can be viewed whenever
 - better and cooler graphs
 
## 1 Dec 2026
 - Stage 4 and 5.1 finished
 - ~ 4 hours
 - Added a somewhat type of menu 
 - In the menu people can choose 3 options which are full simulation, users choice of angles and a set of prefixed angles(might remove for other features)
 - Added another type of curve ( range over angle)
 - The new curve is like a summary of the old curve
 - Replaced the tick locator with a much better and more accurate and readable tick locator, MaxNLocator gives much better intervals for all values big or small
 - The dt at 0.01 s is providing some small inaccuracies with the output(need to find a way for that) (proof angle 60 and 30)
 - Best angle is still 45°(without air resistance)
 - Many bug fixes and quality of life improvement made
 - Added planets
 - Each planet has their own gravity which can affect the graph and range
 - Problem:
          - The 90° x-axis shows 1e-15 because of floating-point error.
          -  if user does a full 1 to 89 angle at speed 1, the range over angle graph is jagged. Due to dt is a coarse relative a 0.1m range
          - The problem with phobos and low gravity moons is that they have 30 mil steps which is a lot and really slow. Need to find a way for that

## 2 Dec 2026
 - Stage 5 finished 
 - ~ 4 hours
 - Added multiple worlds
 - User can access these multiple worlds and compare their gravity
 - User can choose between one world or multiple worlds
 - One graph will compare the worlds gravity side by side(limited to only one angle but will increase later)
 - Was going to use numbers but changed it to names as it is easier for the user

## 3 Dec 2026
 - Stage 6 finished
 - ~3 hours 15 min
 - Now there are launch heights, normally when people launch a thing they are not on flat terrains, hence now launch heights
 - If the object is launched from a height it can also be aimed down with negative angles 
 - Best angle from a 20m cliff is 35°.This is because now longer time also matters more as air time corresponds to longer travel but only with enough horizontal speed
 - 

## 4 Dec 2026
 - Stage 7 partially done
 - ~ 3H and 30 min
 - Started refracting in a github branch so my main will not be affected
 - This will remove redundant loops and make my code more readable and efficient
 - Bug fixes and debugging will also be much more easier
 - I can add better elements easier without recoding the entire thing
 - Wrote a few functions which i can use as these appear multiple times hence making it easier for debugging
 - Also wrote a test so i can see if my code bugs out anywhere
 - File decreased approx 500 lines

## 5 Dec 2026
 - Stage 7 Refactoring Done
 - ~ 2H 45 min
 - Finished refactoring
 - Decreased calculate lines by 100 plus lines
 - Total lines down by about 800
 - Much easier to read and make new edits
 - New functions added and its much easier to use

## 6 Dec 2026
 - Stage 8 air resistance and stage 9 done
 - ~ 3 Hours 
 - Now learned how air resistance affects speed with drag, drag decelerates horizontal component of speed by k*v*$v_x$ and vertical component by k*v*$v_y$ and also how to calculate k
 - Also gave the user the choice between no drag or drag (however only currently works for sphere)
 - Added presets too, like basketball and ping pong ball
 - Also gave some common drag coefficients if user forgets or does not know
 - Also calculated terminal velocity
 - However if 999kg and 999 radius was entered, the programme cannot calculate above 1 time step as dt is too big  

## 7 Dec 2026
 - Stage 10 done
 - ~ 1 hour
 - Learned RK 4 method for time stepping hence giving a more accurate range and timing
 - Rk4 is just one point in time and it to calculate 4 other points and using a weighted average to calculate a more accurate future speed and point in time
 - Using a ping pongs drag of k = around 0.14, At dt = 0.1, Euler method error was 0.40m while RK4 method error was 0.0053m, and when dt = 0.01, Rk4 method error dropped to 0.000016m
 - Some bug fixes

## 9 Dec 2026
 - Stage 11 done
  ~ 2 Hours 15 min
 - Learned multiple methods, like how to use scale height to calculate drag 
 - Added air densities and scale heights for the other planets and moon and making my simulation more accurate
 - Since drag depends on air density dense places like titan have more drag while phobos has negligible drag resistance
 - Air thins and becomes less dense with height which is what the formula k = k_0 * e^ -h*H where H is the scale height and h is the current height
 - Multiple bugs fixed and managed to get the different k,g, and H in order
 - Some problems include escape velocity. In places like phobos due to weak gravity and low drag escape velocity is like 11m/s and when comparing the moon and earth with high speeds makes it unable to read earth plot due to the moons arc being so much greater
 - Users can now enter wind speed like tailwind or headwind and what will affect drag and range, tailwind makes range longer will headwind makes range shorter

## 15 Dec 2026
 - Stage 12 done and partially done stage 13
 ~ 1 Hours
 - Now wind speed can be added and this will affect range. 
 - Fixed a bug so the dictionary k has no 0 values to ask for wind speed
 - Now added radius which is useful to calculate gravity at different altitudes which is used for drag calculations
 - There are still some bugs to fix

