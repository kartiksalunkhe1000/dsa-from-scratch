"""Day 1 - Basic Maths | 02: Reverse Number."""


class Solution:
    def reverse_number(self, n: int) -> int:
        """Reverse an integer using a while loop (best for interviews)."""
        sign = -1 if n < 0 else 1
        n = abs(n)
        rev = 0

        while n > 0:
            digit = n % 10
            rev = rev * 10 + digit
            n //= 10

        return rev * sign

    def reverse_number_shortcut(self, n: int) -> int:
        """Shortcut using string slicing."""
        sign = -1 if n < 0 else 1
        return int(str(abs(n))[::-1]) * sign

    def reverse_keep_leading_zeros(self, n: int) -> str:
        """Reverse digits as a string to preserve leading zeros (e.g., 1200 -> '0021')."""
        prefix = "-" if n < 0 else ""
        return prefix + str(abs(n))[::-1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [1234, -1200, 1200, 1000, 4500, 1230]
    print("=== Reverse Number ===")
    for num in test_cases:
        print(
            f"n = {num:<6} | int (loop): {sol.reverse_number(num):<6} | "
            f"int (shortcut): {sol.reverse_number_shortcut(num):<6} | "
            f"str: '{sol.reverse_keep_leading_zeros(num)}'"
        )
