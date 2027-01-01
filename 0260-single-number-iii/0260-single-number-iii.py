class Solution:
    def singleNumber(self, nums):
        frequency_map = {}
        
        # Build the frequency map
        for num in nums:
            frequency_map[num] = frequency_map.get(num, 0) + 1
        
        # Find the elements that appear only once
        result = [num for num, count in frequency_map.items() if count == 1]
        
        return result

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna