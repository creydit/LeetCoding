# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        #Binary search -> TC : O(logn)
        lo = 1
        hi = n
        while lo < hi:
            mid = (lo+hi)//2
            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1
        return hi
        #linear search -> TC : O(n)
        '''
        for i in range(1,n+1):
            if isBadVersion(i):
                return i
        '''