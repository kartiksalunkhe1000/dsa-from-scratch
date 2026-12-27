<div align="center">

[← Prev: Reverse Number](../02-reverse-number/README.md) · [📂 Basic Maths](../README.md) · [Next: Armstrong →](../04-armstrong-number/README.md)

# 03 — Palindrome Number

![Time](https://img.shields.io/badge/Time-O(d)-success?style=flat-square)
![Space](https://img.shields.io/badge/Space-O(d)-informational?style=flat-square)
![Script](https://img.shields.io/badge/File-palindrome__number.py-3776AB?style=flat-square&logo=python&logoColor=white)

</div>

---

## 🎯 Problem

A number is a **Palindrome** if it reads the same forward and backward. (Negative numbers are **not** palindromes.)

| Number | Reverse | Palindrome? |
| :-: | :-: | :-: |
| `121` | `121` | ✅ `True` |
| `123` | `321` | ❌ `False` |
| `1221` | `1221` | ✅ `True` |
| `12321` | `12321` | ✅ `True` |
| `120` | `021` | ❌ `False` |
| `-121` | `121-` | ❌ `False` |

---

## 🔍 Dry Run — Two Pointers (`n = 121`)

`s = "121"` (indices: `0='1'`, `1='2'`, `2='1'`)

| Step | `left` | `right` | `s[left]` vs `s[right]` | Result |
| :-: | :-: | :-: | :-: | --- |
| 1 | `0` | `2` | `'1' == '1'` | Move both (`left=1`, `right=1`) |
| 2 | `1` | `1` | Loop stops (`left < right` is `False`) | Return **`True`** ✅ |

---

## 💡 Two Approaches

- **Two Pointers:** Great for explaining step-by-step logic in interviews.
- **String Slicing Shortcut:** `s == s[::-1]` — clean and concise.

> 🎯 **Punchline:** Palindrome = Original Number == Reversed Number!

---

## ▶️ Run

```bash
python palindrome_number.py
```

---

<div align="center">

[← Prev: Reverse Number](../02-reverse-number/README.md) · [📂 Basic Maths](../README.md) · [Next: Armstrong →](../04-armstrong-number/README.md)

</div>
