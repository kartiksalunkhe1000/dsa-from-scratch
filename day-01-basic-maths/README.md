<div align="center">

[🏠 Home](../README.md) · **Day 1 — Basic Maths**

# 🔢 Day 1 — Basic Maths

![Date](https://img.shields.io/badge/Date-27%20Dec%202026-informational?style=flat-square)
![Progress](https://img.shields.io/badge/Basic%20Maths-13%20%2F%2013%20Done-8957e5?style=flat-square)
![Language](https://img.shields.io/badge/Python-Pure%20Python-3776AB?style=flat-square&logo=python&logoColor=white)

</div>

---

## 🎯 Goal

Master the essential number-theory & digit-manipulation patterns that appear everywhere in coding interviews.

```mermaid
flowchart LR
    A["🔢 Digit Tricks\n(01–04)"] --> B["➗ Divisors & Primes\n(05–06)"]
    B --> C["⚡ Smart Math\n(GCD & Perfect)"]
    C --> D["🚀 Ready for Recursion\n& Arrays!"]
```

---

## 📂 Subfolders (One Folder Per Problem)

| # | Folder | Key Trick to Remember | Complexity |
| :-: | --- | --- | :-: |
| 01 | [01-count-digits](./01-count-digits/README.md) | `n //= 10` counts digits; handle `0` → `1` | `O(log n)` |
| 02 | [02-reverse-number](./02-reverse-number/README.md) | `% 10` extracts last digit, `rev * 10 + digit` builds reverse | `O(log n)` |
| 03 | [03-palindrome-number](./03-palindrome-number/README.md) | Compare from both ends with `left` & `right` pointers | `O(d)` |
| 04 | [04-armstrong-number](./04-armstrong-number/README.md) | Sum of `(digit ** total_digits) == n` | `O(log n)` |
| 05 | [05-count-and-print-divisors](./05-count-and-print-divisors/README.md) | `n % i == 0` means `i` divides `n` evenly | `O(n)` |
| 06 | [06-prime-number](./06-prime-number/README.md) | Factor pairs repeat after `√n`, so loop only up to `int(n**0.5) + 1` | `O(√n)` |
| 07 | [07-gcd-hcf](./07-gcd-hcf/README.md) | Euclidean Algorithm: `a, b = b, a % b` until `b == 0` | `O(log min(a,b))` |
| 08 | [08-perfect-number](./08-perfect-number/README.md) | Sum of proper divisors (excluding `n`) equals `n` | `O(n)` |

---

## 🧠 Quick Interview Cheat Sheet

| Operator / Function | What It Does |
| --- | --- |
| `abs(n)` | Removes negative sign |
| `n % 10` | Extracts the last digit |
| `n // 10` | Drops the last digit |
| `rev * 10 + digit` | Appends a digit to build a reversed number |
| `str(n)[::-1]` | Reverses a string (keeps leading zeroes!) |
| `int(n**0.5) + 1` | Upper limit for checking prime factor pairs |
| `a, b = b, a % b` | One step of Euclidean Algorithm for GCD |

---

<div align="center">

[🏠 Home](../README.md) · [Start: 01 Count Digits →](./01-count-digits/README.md)

</div>
