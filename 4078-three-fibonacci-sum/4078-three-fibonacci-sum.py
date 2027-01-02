class Solution:
    def threeFibonacciSum(self, n):
        a, b, c = 0, 1, 1
        while a + b + c < n:
            a, b, c = b, c, b + c
        return a + b + c == n

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna