import random

with open('data.txt', 'w') as file:
    for i in range(500):
        file.write(f"{round(random.randint(-3, 3), 1)} {round(random.uniform(-2.5, -2), 1)}\n")