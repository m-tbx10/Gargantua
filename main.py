import math

hole = 0

dot_x = 10
dot_y = 0


step_size = 0.1
maximum_steps = 500
distance = 0

big_circle = 20

for i in range(maximum_steps):
    dot_x -= step_size
    distance = math.sqrt(dot_x**2 + dot_y**2)
    print(distance)
    if distance < 1:
        print("fell in")
        break
    if distance > big_circle:
        print("escaped")
        break
    
