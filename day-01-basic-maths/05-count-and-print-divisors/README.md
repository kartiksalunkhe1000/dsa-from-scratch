<div align="center">

[← Prev: Armstrong](../04-armstrong-number/README.md) · [📂 Basic Maths](../README.md) · [Next: Prime Number →](../06-prime-number/README.md)

# 05 — Count & Print Divisors

![Time](https://img.shields.io/badge/Time-O(n)-yellow?style=flat-square)
![Space](https://img.shields.io/badge/Space-O(1)-informational?style=flat-square)
![Script](https://img.shields.io/badge/File-count__divisors.py-3776AB?style=flat-square&logo=python&logoColor=white)

</div>

---

## 🎯 Problem

Given a positive integer `n`, **print all its divisors** and **return the total count**.

**Example (`n = 12`):**
Divisors: `1, 2, 3, 4, 6, 12` → **Total Divisors:** `6`

---

## 🔍 Dry Run (`n = 12`)

| `i` | `12 % i` | Divisor? | `count` |
| :-: | :-: | :-: | :-: |
| `1` | `0` | ✅ | `1` |
| `2` | `0` | ✅ | `2` |
| `3` | `0` | ✅ | `3` |
| `4` | `0` | ✅ | `4` |
| `5` | `2` | ❌ | `4` |
| `6` | `0` | ✅ | `5` |
| `7` | `5` | ❌ | `5` |
| `8` | `4` | ❌ | `5` |
| `9` | `3` | ❌ | `5` |
| `10` | `2` | ❌ | `5` |
| `11` | `1` | ❌ | `5` |
| `12` | `0` | ✅ | `6` |

> 🎯 **Punchline:** `%` checks the remainder. When `n % i == 0`, `i` is a divisor — print it and increase `count`!

---

## ▶️ Run

```bash
python count_divisors.py
```

---

<div align="center">

[← Prev: Armstrong](../04-armstrong-number/README.md) · [📂 Basic Maths](../README.md) · [Next: Prime Number →](../06-prime-number/README.md)

</div>
