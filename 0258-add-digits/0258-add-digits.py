class Solution(object):
    def addDigits(self, num):
        num=str(num)
        while len(num)>1:
            num=str(sum(map(int,str(num))))
        return int(num)
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna