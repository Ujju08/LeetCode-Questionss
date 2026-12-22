class Solution:
    def countCommas(self, n: int) -> int:
        # count = 0
        # for i in range (1,n+1):
        #     if i>= 1000:
        #         count +=1
        if(n<1000):
            return 0
        return n-999