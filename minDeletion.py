#   author: sdeabhi



def minDeletion(s, k):
    y = {}
    for i in s:
        if i not in y:
            y[i] = 1
        else:
            y[i] += 1
    t = sorted(y.values(), reverse=True)[k:]
    return sum(t) if len(t) != 0 else 0

print(minDeletion('abc', 2))