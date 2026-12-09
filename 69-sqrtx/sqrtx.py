class Solution:
    def mySqrt(self, x: int) -> int:
        l=0
        r=x
        while l<=r:
            mid=(l+r)//2
            sqrt=mid*mid
            if sqrt==x:
                return mid
            elif sqrt<=x:
                l=mid+1
            else:
                r=mid-1

        return r
        