class Solution(object):
    def triangularSum(self, nums):
        while len(nums)>1:
            temp=[]
            for i in range(len(nums)-1):
                n=(nums[i]+nums[i+1])%10
                temp.append(n)
            nums=temp

        return nums[-1]


        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna