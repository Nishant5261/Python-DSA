class Solution(object):
    def findTheDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        ls1=[ord(i) for i in s]
        lt1=[ord(i) for i in t]
        nl=ls1+lt1
        res=nl[0]
        for i in range(1,len(nl)):
            res=res^nl[i]
        return chr(res)
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna