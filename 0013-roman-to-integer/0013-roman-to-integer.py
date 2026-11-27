class Solution(object):
    def romanToInt(self, s):
        sum=0
        ref={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
        for i in range(len(s)):
            if i==len(s)-1:
                sum+=ref[s[i]]
            elif ref[s[i]]<ref[s[i+1]]:
                sum-=ref[s[i]]
            else:
                sum+=ref[s[i]]
        return sum
            
            
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna