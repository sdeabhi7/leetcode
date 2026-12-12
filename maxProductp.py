#   author: sdeabhi



def maxProduct(nums):
    k = []
    for i in nums:
        k.append(abs(i))
    k.sort()
    return k[-2] * k[-1] * 10**5

print(maxProduct([-5,7,0]))