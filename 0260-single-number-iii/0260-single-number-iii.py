class Solution:
    def singleNumber(self, nums):
        s=set()
        for i in nums:
            if i in s:
                s.remove(i)
                continue
            s.add(i)
        return list(s) 

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna