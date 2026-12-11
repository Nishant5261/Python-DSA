class Solution(object):
    def removeDuplicates(self, nums):
        if len(nums)==0:
            return 1
        i=0
        while i<len(nums)-1:
            j=i+1
            if nums[j]==nums[i]:
                nums.pop(j)
            else:
                i=j
        return i+1

        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna