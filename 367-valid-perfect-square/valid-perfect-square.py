class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        l=0
        r=num
        while l<=r:
            mid=(l+r)//2
            sqrt=mid*mid
            if sqrt==num:
                return True
            elif sqrt<=num:
                l=mid+1
            else:
                r=mid-1
        return False                

            
         
        