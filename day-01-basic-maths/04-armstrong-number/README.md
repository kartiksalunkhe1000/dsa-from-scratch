<div align="center">

[← Prev: Palindrome](../03-palindrome-number/README.md) · [📂 Basic Maths](../README.md) · [Next: Divisors →](../05-count-and-print-divisors/README.md)

# 04 — Armstrong Number

![Time](https://img.shields.io/badge/Time-O(log%20n)-success?style=flat-square)
![Space](https://img.shields.io/badge/Space-O(1)-informational?style=flat-square)
![Script](https://img.shields.io/badge/File-armstrong__number.py-3776AB?style=flat-square&logo=python&logoColor=white)

</div>

---

## 🎯 Problem

An **Armstrong Number** equals the sum of each digit raised to the power of the **total number of digits**.

**Example (`153` has 3 digits):**
`1³ + 5³ + 3³ = 1 + 125 + 27 = 153` ✅

**Example (`123` has 3 digits):**
`1³ + 2³ + 3³ = 1 + 8 + 27 = 36 ≠ 123` ❌

---

## 🔍 Dry Run (`n = 153`)

Initial: `num = 153`, `power = 3`, `total = 0`

| Iteration | `num` | `digit = num % 10` | `digit ** 3` | `total` | `num //= 10` |
| :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | `153` | `3` | `27` | `27` | `15` |
| 2 | `15` | `5` | `125` | `152` | `1` |
| 3 | `1` | `1` | `1` | `153` | `0` (stop) |

`total == n` → `153 == 153` → **`True`** ✅

---

## 📋 Practice Examples

| Number | Armstrong? |
| :-: | :-: |
| `0` | ✅ `True` |
| `1` | ✅ `True` |
| `153` | ✅ `True` |
| `370` | ✅ `True` |
| `371` | ✅ `True` |
| `407` | ✅ `True` |
| `9474` | ✅ `True` |
| `123` | ❌ `False` |

> 🎯 **Formula:** `Armstrong = sum(digit ** total_digits) == original_number`

---

## ▶️ Run

```bash
python armstrong_number.py
```

---

<div align="center">

[← Prev: Palindrome](../03-palindrome-number/README.md) · [📂 Basic Maths](../README.md) · [Next: Divisors →](../05-count-and-print-divisors/README.md)

</div>
