class Solution(object):
    def getRow(self, rowIndex):
        dp= [1]*(rowIndex+1)
        for i in range(rowIndex+1):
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
        return dp[-1]
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna