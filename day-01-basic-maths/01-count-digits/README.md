<div align="center">

[🏠 Home](../../README.md) · [📂 Basic Maths](../README.md) · [Next: Reverse Number →](../02-reverse-number/README.md)

# 01 — Count Digits

![Time](https://img.shields.io/badge/Time-O(log%20n)-success?style=flat-square)
![Space](https://img.shields.io/badge/Space-O(1)-informational?style=flat-square)
![Script](https://img.shields.io/badge/File-count__digits.py-3776AB?style=flat-square&logo=python&logoColor=white)

</div>

---

## 🎯 Problem

Given an integer `n`, count how many digits it has.

- `1234` → `4`
- `-987` → `3`
- `0` → `1`

---

## 💡 Two Approaches

### 1. While Loop (Best for Interviews)
- Convert `n` to positive using `abs(n)`
- If `n == 0`, return `1`
- Repeatedly divide `n //= 10` and increment `count`

### 2. String Shortcut (Shortest Code)
- `len(str(abs(n)))`
- Example: `n = 1234` → `"1234"` → length `4`

---

## 🔍 Dry Run (`n = 1234`)

| Iteration | `n` | `count` | Next `n //= 10` |
| :-: | :-: | :-: | :-: |
| 1 | `1234` | `1` | `123` |
| 2 | `123` | `2` | `12` |
| 3 | `12` | `3` | `1` |
| 4 | `1` | `4` | `0` (stop) |

**Output:** `4`

---

## ⚡ Complexity

| Approach | Time | Space |
| --- | :-: | :-: |
| While Loop | `O(log₁₀ n)` | `O(1)` |
| `len(str(abs(n)))` | `O(d)` | `O(d)` |

> 🎯 **Punchline:** `abs()` removes the minus sign, `str()` converts to text, and `len()` counts the digits!

---

## ▶️ Run

```bash
python count_digits.py
```

---

<div align="center">

[📂 Basic Maths](../README.md) · [Next: Reverse Number →](../02-reverse-number/README.md)

</div>
