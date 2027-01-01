#   author: sdeabhi



def kthDistinct(arr, k):
    if len(arr) == len(set(arr)):
        return arr[k-1]
    s, y = {}, 0
    for i in arr:
        if i not in s:
            s[i] = 1
        else:
            s[i] += 1
    for h,j in s.items():
        if j == 1:
            y += 1
            if y == k:
                return h
    return ''

print(kthDistinct(['d','b','c','b','c','a'], 2))