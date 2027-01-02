def isqrt_newton(n):
    if n < 0:
        raise ValueError("isqrt() argument must be nonnegative")
    if n < 2:
        return n
    x = n
    y = (x + n // x) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x
class Solution:
    def threeFibonacciSum(self, n):
        if n % 2:
            return False  # the sum is always 2 * c, so n must be even
        c = n // 2
        is_square = lambda x: isqrt_newton(x) ** 2 == x
        return is_square(5 * c * c + 4) or is_square(5 * c * c - 4)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna