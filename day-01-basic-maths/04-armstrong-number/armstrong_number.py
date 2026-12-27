"""Day 1 - Basic Maths | 04: Armstrong Number."""


class Solution:
    def is_armstrong(self, n: int) -> bool:
        """Check Armstrong number using a while loop."""
        if n < 0:
            return False

        num = n
        power = len(str(n))
        total = 0

        while num > 0:
            digit = num % 10
            total += digit**power
            num //= 10

        return total == n

    def is_armstrong_shortcut(self, n: int) -> bool:
        """One-line generator shortcut."""
        if n < 0:
            return False

        power = len(str(n))
        return sum(int(digit) ** power for digit in str(n)) == n


if __name__ == "__main__":
    sol = Solution()
    test_cases = [0, 1, 153, 370, 371, 407, 9474, 123, -153]
    print("=== Armstrong Number ===")
    for num in test_cases:
        print(f"n = {num:<6} | While Loop: {sol.is_armstrong(num)} | Shortcut: {sol.is_armstrong_shortcut(num)}")
