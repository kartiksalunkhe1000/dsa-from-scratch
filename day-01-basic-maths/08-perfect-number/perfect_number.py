"""Day 1 - Basic Maths | 08: Perfect Number."""


class Solution:
    def is_perfect_number(self, n: int) -> bool:
        """Check if n equals the sum of its positive proper divisors (excluding n)."""
        if n <= 1:
            return False

        total = 0
        for i in range(1, n):
            if n % i == 0:
                total += i

        return total == n


if __name__ == "__main__":
    sol = Solution()
    test_cases = [1, 6, 12, 28, 496]
    print("=== Perfect Number ===")
    for num in test_cases:
        print(f"n = {num:<4} -> {sol.is_perfect_number(num)}")
