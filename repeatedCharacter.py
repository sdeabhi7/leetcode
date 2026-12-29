#   author: sdeabhi




def repeatedCharacter(s):
    value = {}
    for i in s:
        if i in value:
            return i
        else:
            value[i] = 1

print(repeatedCharacter('abccbaacz'))