class Solution(object):
    def applyOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        i=0
        for _ in range(len(nums)-1):
            if nums[i]==0:
                nums.append(nums.pop(i))
                continue
            elif nums[i]==nums[i+1]:
                nums[i]*=2
                nums.pop(i+1)
                nums.append(0)
            i+=1
        return nums
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna