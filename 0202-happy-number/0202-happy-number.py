class Solution(object):
    def isHappy(self, n):
        c=0
        while n>1:
            temp=0
            for i in str(n):
                temp+=int(i)**2
            n=int(temp)
            c+=1
            if c==10:
                return False
        return True
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna