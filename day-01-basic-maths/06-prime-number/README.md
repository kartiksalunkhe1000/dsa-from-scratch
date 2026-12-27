<div align="center">

[← Prev: Divisors](../05-count-and-print-divisors/README.md) · [📂 Basic Maths](../README.md) · [Next: GCD / HCF →](../07-gcd-hcf/README.md)

# 06 — Prime Number (Brute Force & Optimized `√n`)

![Brute Force](https://img.shields.io/badge/Brute%20Force-O(n)-yellow?style=flat-square)
![Optimized](https://img.shields.io/badge/Optimized-O(%E2%88%9An)-success?style=flat-square)
![Script](https://img.shields.io/badge/File-prime__number.py-3776AB?style=flat-square&logo=python&logoColor=white)

</div>

---

## 🎯 Problem

A **Prime Number** has **exactly 2 positive divisors**: `1` and itself.
*(Note: `1` is **not** prime!)*

- Prime: `2, 3, 5, 7, 29` ✅
- Not Prime: `1, 12, 36, 49` ❌

---

## 💡 Why Checking Up to `√n` Is Enough!

Look at the factor pairs of **`n = 36`** (`√36 = 6`):

| Small Factor | Big Partner | Product |
| :-: | :-: | :-: |
| `1` | `36` | `1 × 36 = 36` |
| `2` | `18` | `2 × 18 = 36` |
| `3` | `12` | `3 × 12 = 36` |
| `4` | `9` | `4 × 9 = 36` |
| **`6`** | **`6`** | **`6 × 6 = 36`** |
| `9` | `4` | *(same pair reversed!)* |
| `12` | `3` | *(same pair reversed!)* |
| `18` | `2` | *(same pair reversed!)* |

After `√36 = 6`, no *new* factor pairs appear — the smaller partners (`2, 3, 4`) were already checked!

> 🧠 **Golden Rule:** If a number has two factors, **at least one** of them must be `≤ √n`. (Don't forget `int(n**0.5) + 1` so perfect squares like `49 = 7 × 7` are caught!)

---

## 🔍 Dry Run — Optimized (`n = 29`)

`29**0.5 ≈ 5.38` → `int(5.38) + 1 = 6` → check `i = 2, 3, 4, 5`

| Iteration | `i` | `29 % i` | Divisible? |
| :-: | :-: | :-: | :-: |
| 1 | `2` | `1` | ❌ |
| 2 | `3` | `2` | ❌ |
| 3 | `4` | `1` | ❌ |
| 4 | `5` | `4` | ❌ |

No divisor found → **`True`** (`29` is Prime!) ✅

---

## ⚡ Brute Force vs Optimized

| Feature | Brute Force | Optimized (`√n`) |
| --- | --- | --- |
| Loop | `range(2, n)` | `range(2, int(n**0.5) + 1)` |
| Checks for `n = 29` | `27` | **`4`** |
| Time Complexity | `O(n)` | **`O(√n)`** |
| Space Complexity | `O(1)` | `O(1)` |

> 🎯 **Punchline:** Factor pairs come in twos — after `√n`, you only see reversed pairs!

---

## ▶️ Run

```bash
python prime_number.py
```

---

<div align="center">

[← Prev: Divisors](../05-count-and-print-divisors/README.md) · [📂 Basic Maths](../README.md) · [Next: GCD / HCF →](../07-gcd-hcf/README.md)

</div>
