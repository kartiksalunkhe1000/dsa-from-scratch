"""Day 1 - Basic Maths | 07: GCD / HCF (Brute Force & Euclidean Algorithm)."""


class Solution:
    def gcd_brute_force(self, a: int, b: int) -> int:
        """Check every integer from 1 to min(a, b) -> O(min(a, b))."""
        a = abs(a)
        b = abs(b)

        if a == 0:
            return b
        if b == 0:
            return a

        gcd_val = 1
        for i in range(1, min(a, b) + 1):
            if a % i == 0 and b % i == 0:
                gcd_val = i
        return gcd_val

    def gcd_euclidean(self, a: int, b: int) -> int:
        """Euclidean Algorithm -> O(log min(a, b))."""
        while b != 0:
            a, b = b, a % b
        return abs(a)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [(48, 18), (12, 18), (7, 13), (0, 15), (-48, 18)]
    print("=== GCD / HCF ===")
    for a, b in test_cases:
        print(
            f"({a:>3}, {b:>2}) | Brute Force: {sol.gcd_brute_force(a, b):<3} | "
            f"Euclidean: {sol.gcd_euclidean(a, b)}"
        )
