
order = ["r", "o", "y", "g", "b", "v"]
def getDistance(current, target):
    if current == target:
        return len(order)
    currentIndex = order.index(current)
    targetIndex = order.index(target)
    print(currentIndex, targetIndex)
    dist = (targetIndex + len(order) - currentIndex) % len(order)    
    if dist == 0:
        dist = len(order)
    return dist


totalDist = 0
pos = 0
instructions = "vgovogorroggbbgoobovbrgbvggrbvoggbvorbvbvovvovorogbrvrvrogggogoggvggrgrrbgogbborbbgbbrbrorgvgrvgbggrrbrrvvggovogvgrborbobrbogovroogvggrgrorbrovrogroggbvgggbgoorrrbrvogvbvvoooogrvvvbbvggoroggrvbogrrvorvbrbovbgvborogrgrbgbggrrrrvvrrbgorgborbvgrvrrogrggrrggrbbbbvovrorrrrvbvorgrvogbvgoorbvggggrogobvbgvgvoogrgvoggbbvogogbrgggvbvovvvbvrogorvbrbrrrrvovggrrvogoggrovvgggggbrbbbvbvgbogobbvrgvobvbgvbbvvgorvgrgogoobgvrvbvggorrrogrrbgbvgooggggoogogbgrrvoorrvgvbrgorgggbgvgovrrvrbgvgrrrvgogrvrgobggvbrgbgrvoggggovogorovvvorrgrorvorbvvrrgbbrgbrggbvggbbrorggboggvrobvbrgoorgvgrrbrovgrgbrgrobbgvvgbbooogovogvgovrbrogvrrvoborggvrvrvvrrgvvggvgbvogggrvgoogvrgrvrroggbrgvgbgorbgorrgbbvgbbbgovrvvgorrbvgvbvovvoovvgvgggbooovrvrrrgogbbogbgogrbrbbgrvbbrbvbgvrbgobgrobgggggorgggrrgoggrgrgvrrbgbobggbvrbrbggrogrborvvvbrbbrogrrggrovgrgvovgvorrrogobgogrvogvrgrgvovrgvgrrrrgobgvrvrbbgrgoorgrgbggrrobbgborbogbbvrvobgbbggbggogorrgoovoggobgggvvovbrogggvbgogobobgvbgbgogrvvbrgvrgrgbovbogrobogbogoogorbrgbrrbrrgroogggrbbggrbbggvborgroogrvrgvovvvooobbggrogvobogvgobooogoooggrogooggvvborogrgbbooorgvgovb"
current = "r"

for instruction in instructions:
    print(f"---{instruction}---")
    dist = getDistance(current, instruction)

    totalDist += dist
    current = instruction

print(totalDist)


remaining = [instructions.count("r"), instructions.count("o"), instructions.count("y"), instructions.count("g"), instructions.count("b"), instructions.count("v")]

totalRemaining = 0
for r in remaining:
    totalRemaining += r

print(totalRemaining)
current = "r"
totalDist = 0
while totalRemaining > 0:
    bestDist = 0
    sym = -1
    for symbol in range(len(remaining)):
        if remaining[symbol] == 0: # if no more remaining
            continue # go to next symbol

        dist = getDistance(current, order[symbol])
        if sym == -1 or dist > bestDist:
            sym = symbol
            bestDist = dist

    print(*remaining)
    print(f"Best: {bestDist}, {current} -> {order[sym]}")
    current = order[sym]
    totalDist += bestDist
    remaining[sym] -= 1
    totalRemaining -= 1

print(totalDist)
