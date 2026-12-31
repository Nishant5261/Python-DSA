from functools import reduce
import operator
class Solution(object):
    def findDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        #n = len(nums) - 1
        #duplicate = reduce(operator.xor, nums) ^ reduce(operator.xor, range(1, n + 1))
        #return duplicate
        hash=[0]*(len(nums)-1)
        for i in nums:
            if hash[i-1]:
                return i
            hash[i-1]=1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna