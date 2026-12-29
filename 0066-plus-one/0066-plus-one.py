class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        carry=False
        for i in range(-1,-(len(digits)+1),-1):
            last=digits[i]
            if last==9:
                digits[i]=0  
                carry=True         
            else:
                digits[i]=last+1
                return digits
        digits.insert(0,1)
        return digits

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna