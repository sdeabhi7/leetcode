#   author: sdeabhi



def isPrefixString(s, words):
    k = ''
    for i in words:
        if len(k) < len(s):
            if i in s:
                k += i
            else:
                return False
    return k == s

print(isPrefixString('iloveleetcode', ['i','love','leetcode','apples']))
