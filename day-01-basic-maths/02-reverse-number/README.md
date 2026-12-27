<div align="center">

[← Prev: Count Digits](../01-count-digits/README.md) · [📂 Basic Maths](../README.md) · [Next: Palindrome →](../03-palindrome-number/README.md)

# 02 — Reverse Number

![Time](https://img.shields.io/badge/Time-O(log%20n)-success?style=flat-square)
![Space](https://img.shields.io/badge/Space-O(1)-informational?style=flat-square)
![Script](https://img.shields.io/badge/File-reverse__number.py-3776AB?style=flat-square&logo=python&logoColor=white)

</div>

---

## 🎯 Problem

Given an integer `n`, reverse its digits while keeping its original sign.

- `1234` → `4321`
- `-1200` → `-21`

---

## 🔍 Dry Run (`n = -1200`)

Initial: `sign = -1`, `n = 1200`, `rev = 0`

| Iteration | `n` | `digit = n % 10` | `rev = rev * 10 + digit` | `n //= 10` |
| :-: | :-: | :-: | :-: | :-: |
| 1 | `1200` | `0` | `0` | `120` |
| 2 | `120` | `0` | `0` | `12` |
| 3 | `12` | `2` | `2` | `1` |
| 4 | `1` | `1` | `21` | `0` (stop) |

Return `rev * sign` → `21 * -1` = **`-21`**

---

## 💡 Wait — Where Did the Zeros Go in `1200`?

In math, leading zeros have no value:
`0021 = 21`, `0005 = 5`, `0123 = 123`

| Original | Reversed Digits | Integer Output (`int`) | String Output (`str`) |
| :-: | :-: | :-: | :-: |
| `1234` | `4321` | `4321` | `"4321"` |
| `1200` | `0021` | `21` | `"0021"` |
| `1000` | `0001` | `1` | `"0001"` |
| `4500` | `0054` | `54` | `"0054"` |
| `1230` | `0321` | `321` | `"0321"` |

> 🧠 **Key Difference:**
> - `int` does **not** keep leading zeros (`1200` → `21`).
> - `str` **does** keep leading zeros (`str(1200)[::-1]` → `"0021"`).

---

## 🧠 Cheat Sheet

| Code | Meaning |
| --- | --- |
| `abs(n)` | Remove negative sign |
| `n % 10` | Extract last digit |
| `rev * 10 + digit` | Build reversed number |
| `n //= 10` | Remove last digit |
| `rev * sign` | Restore original sign |

> 🎯 **Punchline:** `% 10` takes the last digit, `// 10` removes it, and `rev * 10 + digit` builds the reverse!

---

## ▶️ Run

```bash
python reverse_number.py
```

---

<div align="center">

[← Prev: Count Digits](../01-count-digits/README.md) · [📂 Basic Maths](../README.md) · [Next: Palindrome →](../03-palindrome-number/README.md)

</div>
