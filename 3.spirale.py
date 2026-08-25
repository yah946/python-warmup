import math
import matplotlib.pyplot as plt

def calcXa(angle,radius):
    return math.cos(angle)*radius
def calcYa(angle,radius):
    return math.sin(angle)*radius
def saveSpiraleDateIntoFile():
    angleTheta = 0
    radius = 0.5
    with open('spirale.dat', 'w') as f:
        while angleTheta < (4*math.pi):
            f.write(f"{calcXa(angleTheta,radius):10.5f} {calcYa(angleTheta,radius):10.5f}\n")
            angleTheta = angleTheta + 0.1
            radius = radius + 0.1

def drawSpiral():
    x = []
    y = []
    with open("spirale.dat", "r") as f_in:
        for line in f_in:
            coords = line.split()
            x.append(float(coords[0]))
            y.append(float(coords[1]))

    fig, ax = plt.subplots(figsize=(8,8))
    mini = min(x+y) - 2
    maxi = max(x+y) + 2
    ax.set_xlim(mini, maxi)
    ax.set_ylim(mini, maxi)
    ax.plot(x, y)
    fig.savefig("spirale.png")
def main():
    saveSpiraleDateIntoFile()
    drawSpiral()

main()
    