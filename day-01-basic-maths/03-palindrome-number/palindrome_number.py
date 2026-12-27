"""Day 1 - Basic Maths | 03: Palindrome Number."""


class Solution:
    def is_palindrome(self, n: int) -> bool:
        """Check palindrome using two pointers (best for interview logic)."""
        if n < 0:
            return False

        s = str(n)
        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1

        return True

    def is_palindrome_shortcut(self, n: int) -> bool:
        """Shortcut using string slicing."""
        if n < 0:
            return False
        s = str(n)
        return s == s[::-1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [121, 123, 1221, 12321, 120, -121, 0]
    print("=== Palindrome Number ===")
    for num in test_cases:
        print(f"n = {num:<6} | Two Pointers: {sol.is_palindrome(num)} | Shortcut: {sol.is_palindrome_shortcut(num)}")
