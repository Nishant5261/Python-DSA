class Solution(object):
    def tribonacci(self, n):
        dp=[0]*(n+1)
        for i in range(1,n+1):
            if i==1 or i==2:
                dp[i]=1
                continue
            dp[i]=dp[i-1]+dp[i-2]+dp[i-3]
        return dp[-1]
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna