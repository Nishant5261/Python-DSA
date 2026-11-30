class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        i=0
        j=0
        m=0
        temp=0
        while j<len(nums):
            if nums[j]==1:
                j+=1
                temp+=1
            else:
                m=max(m,temp)
                temp=0
                j+=1
                i=j
        m=max(m,temp)
        return m

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna