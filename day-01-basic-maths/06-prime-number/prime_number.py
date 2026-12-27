"""Day 1 - Basic Maths | 06: Prime Number (Brute Force & Optimized sqrt(n))."""


class Solution:
    def is_prime_brute_force(self, n: int) -> bool:
        """Check every integer from 2 to n - 1 -> O(n)."""
        if n <= 1:
            return False

        for i in range(2, n):
            if n % i == 0:
                return False
        return True

    def is_prime_optimized(self, n: int) -> bool:
        """Check only up to sqrt(n) because factor pairs repeat after sqrt(n) -> O(sqrt(n))."""
        if n <= 1:
            return False

        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    test_cases = [1, 2, 3, 12, 29, 36, 49, 97]
    print("=== Prime Number ===")
    for num in test_cases:
        print(
            f"n = {num:<4} | Brute Force: {sol.is_prime_brute_force(num)!s:<5} | "
            f"Optimized (sqrt): {sol.is_prime_optimized(num)}"
        )
