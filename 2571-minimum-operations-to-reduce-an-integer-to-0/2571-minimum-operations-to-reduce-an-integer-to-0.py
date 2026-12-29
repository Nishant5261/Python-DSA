class Solution(object):
    def move(self,n):
        mn=0
        mx=0
        for i in range(18):
            if 2**i==n:
                return 1
            elif 2**i>n:
                mx=2**i
                mn=2**(i-1)
                break
        n=min(abs(n-mx),abs(n-mn))        
        return 1+self.move(n)
        
    def minOperations(self, n):
        """
        :type n: int
        :rtype: int
        """
        return self.move(n)
        
        

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna