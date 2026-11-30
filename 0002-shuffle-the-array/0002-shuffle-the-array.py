class Solution(object):
    def shuffle(self, nums, n):
        """
        :type nums: List[int]
        :type n: int
        :rtype: List[int]
        """
        i=0
        j=i+n
        ans=[]
        while i<n:
            ans.append(nums[i])
            i+=1
            ans.append(nums[j])
            j+=1
        if j<len(nums)-1:
            for k in range(j,n):
                ans.append(nums[j])
        return ans
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna