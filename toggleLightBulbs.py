#   author: sdeabhi



def toggleLightBulbs(bulbs):
    k = {}
    for i in bulbs:
        if i not in k:
            k[i] = 1
        else:
            k[i] += 1
    return sorted([i for i, j in k.items() if j % 2 != 0])

print(toggleLightBulbs([10,30,20,10]))
