class Solution:
    def rob(self, nums):
        n = len(nums)
        dp = [-1] * n

        def helper(idx):
            if idx >= n:
                return 0

            if dp[idx] != -1:
                return dp[idx]

            rob = nums[idx] + helper(idx + 2)
            skip = helper(idx + 1)

            dp[idx] = max(rob, skip)
            return dp[idx]

        return helper(0)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna