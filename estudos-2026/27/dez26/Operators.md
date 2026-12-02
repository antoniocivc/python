# Python Operators

Operators perform actions on values and variables. For example, `+` adds two numbers, and `==` checks whether two values are equal.

## 1. Arithmetic Operators

Perform calculations.

```python
10 + 3   # 13   — addition
10 - 3   # 7    — subtraction
10 * 3   # 30   — multiplication
10 / 4   # 2.5  — division
10 // 4  # 2    — floor division
10 % 4   # 2    — remainder
2 ** 3   # 8    — exponentiation
```

## 2. Assignment Operators

Assign a value to a variable or update its current value. For example, `score += 3` is shorthand for `score = score + 3` when working with numbers.

```python
score = 10   # Assign 10
score += 3   # Add 3, giving 13
score -= 2   # Subtract 2, giving 11
score *= 2   # Multiply by 2, giving 22
```

Other arithmetic assignment operators include `/=`, `//=`, `%=`, and `**=`.

## 3. Comparison Operators

Compare two values and return `True` or `False`.

```python
10 == 10  # True  — equal to
10 != 3   # True  — different from
10 > 3    # True  — greater than
10 < 3    # False — less than
10 >= 10  # True  — greater than or equal to
10 <= 3   # False — less than or equal to
```

## 4. Logical Operators

Combine or negate conditions. With Boolean values, `and` requires both conditions to be true, `or` requires at least one, and `not` reverses the result.

```python
age = 20
has_ticket = False

age >= 18 and has_ticket  # False
age >= 18 or has_ticket   # True
not has_ticket            # True
```

## 5. Membership Operators

Check whether a value is present in a collection or a substring appears in a string. In a dictionary, `in` checks the keys.

```python
"Python" in ["Python", "Linux"]   # True
"Java" not in ["Python", "Linux"] # True
"Py" in "Python"                 # True
"name" in {"name": "Ana"}        # True
```

## 6. Identity Operators

Check whether two references point to the same object. Use `==` to compare values and `is` to compare object identity.

```python
first = [1, 2]
second = [1, 2]
alias = first

first == second     # True  — the lists have equal values
first is second     # False — they are separate objects
first is alias      # True  — both names refer to the same object
first is not second # True  — they are separate objects
```

## 7. Bitwise Operators

Work with the individual binary bits of integers. For example, `6` is `110` in binary, and `3` is `011`.

```python
6 & 3   # 2  — AND
6 | 3   # 7  — OR
6 ^ 3   # 5  — XOR
~6      # -7 — bitwise inversion
6 << 1  # 12 — shift left by one bit
6 >> 1  # 3  — shift right by one bit
```

## Operator Precedence

Python evaluates multiplication before addition. Use parentheses to group the operation you want evaluated first.

```python
2 + 3 * 4    # 14
(2 + 3) * 4  # 20
```