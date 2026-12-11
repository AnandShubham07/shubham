class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """ 
        dp={}
        def climbing(n):
            if(n==1):
                return 1
            elif(n==2):
                return 2
            if n in dp:
                return dp[n]
            else:
                dp[n]=climbing(n-1)+climbing(n-2)
                return dp[n]
        return climbing(n)
       