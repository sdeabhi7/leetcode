#   author: sdeabhi



def checkString(s):
    if 'b' in s:
        b = s.index('b')
        for i in range(len(s)):
            if s[i] == 'a' and i > b:
                return False
    return True


print(checkString('aaabbb'))
