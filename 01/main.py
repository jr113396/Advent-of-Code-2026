with open("input.txt", "r") as f: # read the file
    lines = f.readlines()

print(lines)
uses = {}
for line in lines: # and work out how many time each number is used
    line = line.strip()
    if line not in uses:
        uses[line] = 0

    uses[line] += 1


def findN(func, uses, maxNum = 3):
    top = []
    for val in uses.keys():
        if len(top) < maxNum or func(top[maxNum-1][1], uses[val]):
            # insert it
            pos = 0
            for i, topVal in enumerate(top):
                if func(topVal[1], uses[val]):
                    print(f"Needs replacing at {i}")
                    pos = i
                    break
            try:
                top.insert(pos, [int(val), uses[val]])
            except:
                pass
            while len(top) > maxNum:
                top.pop(len(top) -1) # remove the last item
    return top

def greaterThan(a, b): # for finding the maximum uses
    return a < b

def lessThan(a, b): # for finding the minimum uses
    return a > b

top = findN(greaterThan, uses)
print(top)
total = 1
for val in top:
    total *= val[0]

print(f"Top Total: {total}")



bottom = findN(lessThan, uses)
print(bottom)
total = 1
for val in bottom:
    total *= val[0]

print(f"Bottom Total: {total}")



