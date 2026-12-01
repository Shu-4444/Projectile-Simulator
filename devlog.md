# Devlog

## Ideas for later
 - maybe using numpy
 - technique called blitting and using bisect for the math
 - ok its hard to tell what line is what so im considering of using some sort of highlight function which can help see which angles are better that the others
 - i also want users to add more than one angle if they want to compare the angles  
 - thinking of adding air resistance which affects drag using shape and weight and smoothness
 - need to make calculations faster and capable of handling millions of calculations

## 30 Nov 2026
 - Stage 1 - 3 done and stage 4 partially done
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


