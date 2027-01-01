#   author: sdeabhi



def reverseWords(s):
    return ' '.join(s.split()[::-1])

print(reverseWords('the sky is blue'))

# def reverseWords(s):
#     value = []
#     for i in s.split():
#         value.append(i[::-1])
#     return ' '.join(value)