from main import simulate

dts = [0.1,0.01,0.001,0.0001, 0.00001, 0.000001]
for dt in dts:
    x,y,t,status = simulate(20,45,9.81,0,0.14,euler=True,step=dt)
    if status == 'escaped' :
        print("Object has escaped")
    else:
        print(f'range = {x[-1]}')
        print(dt)
        print(abs(x[-1] - 9.57571))

for dt in dts:
    x,y,t,status = simulate(20,45,9.81,0,0.14,euler=False,step=dt)
    if status == 'escaped':
        print('Object has escaped')
    else:
        print(f'range = {x[-1]}')
        print(dt)
        print(abs(x[-1] - 9.57571))