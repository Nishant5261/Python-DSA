class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        N=abs(n)
        def rec(n):
            if n==0:
                return 1
            temp=rec(n//2)
            if n%2==0:
                return temp*temp
            else:
                return x*temp*temp
        
        ans=rec(N)
        return 1/ans if n<0 else ans 
            
        


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna