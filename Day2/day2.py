file = open("input.txt")

items = []

for line in file:
    ranges = line.split(",")
    for line in ranges:
        nums = line.split("-")
        first = int(nums[0])
        second = int(nums[1])
        items.append((first,second))


def round1():
    idSum = 0
    for item in items:
        print(item)
        start,end = item
        for i in range(start,end+1):
            valid = True
            stringNum = str(i)
            length = len(stringNum)
            if length % 2 == 0:
                leftString = stringNum[0:length//2]
                right = stringNum[length//2:]
                if leftString == right:
                    valid = False
                    idSum+= i

    print(idSum)


def round2():
    idSum = 0
    for item in items:
        
        start,end = item
        for i in range(start,end+1):
            added = False
            stringNum = str(i)
            length = len(stringNum)
            for j in range(1,len(stringNum)):
                if added:
                    break
                # print("Produced substrings")
                substrings = [stringNum[k: k+j] for k in range(0,len(stringNum),j)]
                seenItems = {}
                for substring in substrings:
                    # print(substring)
                    seenItems[substring] = seenItems.get(substring,0)+1
                    # print(seenItems)
                if(len(seenItems) == 1):
                    # print("Added Invalid")
                    # print(i)
                    idSum+=i
                    added=True
                                
    print(idSum)  



round2()
