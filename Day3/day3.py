file = open("input.txt")

lines = []


for line in file:
    lines.append(line.strip())


def round1():
    res = 0
    for line in lines:
        highest = 0
        highestIndex = -1
        for i in range(0,len(line)-1):
            num = int(line[i])
            if num > highest:
                highest = num
                highestIndex = i
            if num == 9:
                break
        print(f"Highest is {highest}")
        
        secHigh = 0
        secHIndex = -1
        for i in range(highestIndex+1,len(line)):
            num = int(line[i])
            if num > secHigh:
                secHigh = num
                secHIndex = i
            if num == 9:
                break
        print(f"Second highest is {secHigh}")
        voltage = int(str(highest)+(str(secHigh)))
        
        print(f"Voltage is {voltage}")
        res += voltage


    print(res)



def round2():
    res = 0
    numsToPick = 12
    
    for line in lines:
        ans = ""
        highestIndex = -1
        for j in range(1,numsToPick+1):
            
            highest = 0
            
            for i in range(highestIndex+1,len(line)-(numsToPick-j)):
                num = int(line[i])
                if num > highest:
                    highest = num
                    highestIndex = i
                if num == 9:
                    break
            ans+=str(highest)
        print(f"Line best was {ans}")
        res+=int(ans)


    print(res)

round2()