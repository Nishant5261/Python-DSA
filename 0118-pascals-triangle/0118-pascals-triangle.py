class Solution(object):
    def generate(self, numRows):
        dp=[1]*numRows
        for i in range(numRows):
            if i==0:
                dp[i]=[1]
                continue
            elif i==1:
                dp[i]=[1,1]
                continue
            else:
                temp=[]
                prev=dp[i-1]
                for j in range(0,len(prev)-1):
                    k=j+1
                    temp.append(prev[j]+prev[k])
                dp[i]=[1]+temp+[1]
        return dp

        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna