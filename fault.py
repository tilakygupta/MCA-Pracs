import random

checkpoint = 0

try:
    for step in range(1,6):
        print("Step ",step)

        checkpoint = step

        if random.random() < 0.5:
            raise Exception("System Crash")

except:
    print("Failure Detected!")
    print("Recovering from checkpoint:", checkpoint)