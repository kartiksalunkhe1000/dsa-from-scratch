<div align="center">

[← Prev: Prime Number](../06-prime-number/README.md) · [📂 Basic Maths](../README.md) · [Next: Perfect Number →](../08-perfect-number/README.md)

# 07 — GCD / HCF (Brute Force & Euclidean Algorithm)

![Brute Force](https://img.shields.io/badge/Brute%20Force-O(min(a%2Cb))-yellow?style=flat-square)
![Optimized](https://img.shields.io/badge/Euclidean-O(log%20min(a%2Cb))-success?style=flat-square)
![Script](https://img.shields.io/badge/File-gcd.py-3776AB?style=flat-square&logo=python&logoColor=white)

</div>

---

## 🎯 Problem

**GCD (Greatest Common Divisor)** is the largest positive integer that divides both `a` and `b` evenly.

**Example (`a = 48, b = 18`):**
- Divisors of `48`: `1, 2, 3, 4, 6, 8, 12, 16, 24, 48`
- Divisors of `18`: `1, 2, 3, 6, 9, 18`
- Common divisors: `1, 2, 3, 6` → **GCD = `6`** ✅

---

## 🚀 Two Approaches

### 1. Brute Force — `O(min(a, b))`
Check every `i` from `1` to `min(a, b)` where `a % i == 0 and b % i == 0`. Keep updating `gcd = i`.

### 2. Euclidean Algorithm — `O(log min(a, b))` ⭐ *(Best for Interviews!)*
Repeat `a, b = b, a % b` until `b == 0`. Return `abs(a)`.

---

## 🔍 Dry Run — Euclidean Algorithm (`a = 48, b = 18`)

| Iteration | `a` | `b` | `a % b` | New `a` | New `b` |
| :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | `48` | `18` | `12` | `18` | `12` |
| 2 | `18` | `12` | `6` | `12` | `6` |
| 3 | `12` | `6` | `0` | **`6`** | `0` (stop) |

`b == 0` → Return **`6`** ✅ *(Only 3 steps instead of 18!)*

> 🎯 **Punchline:** Brute Force checks `1` to `min(a, b)`. Euclidean repeats `a, b = b, a % b` until `b == 0`!

---

## ▶️ Run

```bash
python gcd.py
```

---

<div align="center">

[← Prev: Prime Number](../06-prime-number/README.md) · [📂 Basic Maths](../README.md) · [Next: Perfect Number →](../08-perfect-number/README.md)

</div>
