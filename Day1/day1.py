

rotations = []

file = open("input.txt")

for line in file:
    newLine = line.strip()
    direction = newLine[0:1]
    num = int(newLine[1:])
    rotations.append([direction,num])

def round1():
    pos = 50
    count = 0
    for rotation in rotations:
        direction = rotation[0]
        num = rotation[1]
        sign = 1
        if direction == 'L':
            sign = -1
        
        prev = pos
        pos = (pos + (sign * num)) % 100
        if pos == 0:
            count+=1


    print(count)





def round2():
    pos = 50
    count = 0
    for rotation in rotations:
        direction = rotation[0]
        num = rotation[1]
        sign = 1
        if direction == 'L':
            sign = -1
        
        fullRotations = num//100
        remaining = num % 100
        print("===================")
        print(f"Starting position is {pos}")
        print(f"Making {num} rotations {direction}")
        print(f"Expecting {fullRotations} full rotations plus extra")
        print(f"Remaining rotations is :{remaining}")
        if direction == 'L':
            if pos-remaining <=0 and pos !=0:
                fullRotations+=1
        if direction == 'R':
            if pos+remaining >= 100:
                fullRotations+=1
        pos = (pos + (sign * num)) % 100
        print(f"Total Rotations are {fullRotations}")
        print("===================")
        count+=fullRotations

    print(count)


round2()