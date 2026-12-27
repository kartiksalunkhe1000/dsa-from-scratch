<div align="center">

[← Prev: GCD / HCF](../07-gcd-hcf/README.md) · [📂 Basic Maths](../README.md) · [🏠 Home](../../README.md)

# 08 — Perfect Number

![Time](https://img.shields.io/badge/Time-O(n)-yellow?style=flat-square)
![Space](https://img.shields.io/badge/Space-O(1)-informational?style=flat-square)
![Script](https://img.shields.io/badge/File-perfect__number.py-3776AB?style=flat-square&logo=python&logoColor=white)

</div>

---

## 🎯 Problem

A **Perfect Number** equals the sum of all its positive **proper divisors** (all divisors **excluding** the number itself).

- **`6`:** `1 + 2 + 3 = 6` ✅ Perfect!
- **`28`:** `1 + 2 + 4 + 7 + 14 = 28` ✅ Perfect!
- **`12`:** `1 + 2 + 3 + 4 + 6 = 16 ≠ 12` ❌ Not Perfect!

---

## 🔍 Dry Run (`n = 28`)

Loop: `for i in range(1, 28):` *(selected divisor steps shown)*

| `i` | `28 % i` | Divisor? | Running `total` |
| :-: | :-: | :-: | :-: |
| `1` | `0` | ✅ | `1` |
| `2` | `0` | ✅ | `3` |
| `4` | `0` | ✅ | `7` |
| `7` | `0` | ✅ | `14` |
| `14` | `0` | ✅ | `28` |

`total == n` → `28 == 28` → **`True`** ✅

> 🎯 **Punchline:** Perfect Number = Sum of Proper Divisors == Original Number (never add `n` itself!).

---

## ▶️ Run

```bash
python perfect_number.py
```

---

<div align="center">

[← Prev: GCD / HCF](../07-gcd-hcf/README.md) · [📂 Basic Maths](../README.md) · [🏠 Home](../../README.md)

</div>
