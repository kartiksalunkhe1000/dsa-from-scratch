"""Day 1 - Basic Maths | 01: Count Digits."""


class Solution:
    def count_digits(self, n: int) -> int:
        """Count digits using a while loop (best for explaining logic in interviews)."""
        n = abs(n)
        if n == 0:
            return 1

        count = 0
        while n > 0:
            count += 1
            n //= 10
        return count

    def count_digits_shortcut(self, n: int) -> int:
        """Shortcut using string conversion."""
        return len(str(abs(n)))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [1234, 0, -987, 7, 100000]
    print("=== Count Digits ===")
    for num in test_cases:
        print(f"n = {num:<7} | While Loop: {sol.count_digits(num)} | Shortcut: {sol.count_digits_shortcut(num)}")
