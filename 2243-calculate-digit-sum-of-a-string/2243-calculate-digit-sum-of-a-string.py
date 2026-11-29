class Solution:
    def digitSum(self, s, k):
        while len(s) > k:
            groups = (s[i:i + k] for i in range(0, len(s), k))
            s = ''.join(str(sum(map(int, g))) for g in groups)
        return s

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna