#   author: sdeabhi



# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l = 1
        r = n
        while l < r:
            m = (l + r) // 2
            temp = isBadVersion(m)
            if temp:
                r = m
            else:
                l = m + 1
        return l