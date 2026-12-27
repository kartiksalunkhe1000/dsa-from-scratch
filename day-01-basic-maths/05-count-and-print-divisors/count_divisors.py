"""Day 1 - Basic Maths | 05: Count & Print Divisors."""


class Solution:
    def count_divisors(self, n: int) -> int:
        """Print every positive divisor of n and return the total count."""
        count = 0
        for i in range(1, n + 1):
            if n % i == 0:
                print(i)
                count += 1
        return count


if __name__ == "__main__":
    sol = Solution()
    for num in [12, 29]:
        print(f"=== Divisors of {num} ===")
        total = sol.count_divisors(num)
        print(f"Total Divisors: {total}\n")
