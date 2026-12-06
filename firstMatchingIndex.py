#   author: sdeabhi



def firstMatchingIndex(s):
    l, r = 0, len(s) - 1
    while l <= r:
        if s[l] == s[r]:
            return l
        l += 1
        r -= 1
    return -1

print(firstMatchingIndex('abcacbd'))
