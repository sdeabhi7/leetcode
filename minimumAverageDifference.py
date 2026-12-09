#   author: sdeabhi



def minimumAverageDifference(nums):
    n, rs, ls, diff, value = len(nums), sum(nums), 0, float('inf'), 0
    for i in range(n):
        ls += nums[i]
        rs -= nums[i]
        la = ls//(i+1)
        ra = 0 if i == n-1 else rs//(n-1-i)
        w = abs(la-ra)
        if w < diff:
            diff = w
            value = i
    return value


print(minimumAverageDifference([2,5,3,9,5,3]))