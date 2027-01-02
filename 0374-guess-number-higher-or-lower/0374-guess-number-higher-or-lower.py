# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num):

class Solution(object):
    def guessNumber(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n==1:
            return 1
        left, right = 1, n
        while left <= right:
            mid = (left + right) // 2
            res=guess(mid)
            if res==0:
                return mid            
            elif res>0:
                left = mid + 1
            else:
                right = mid - 1
        return right
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna