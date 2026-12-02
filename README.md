# Python Studies

This repository is where I practice Python and document what I learn. 
I keep my exercises here and try out different solutions in small scripts and projects.

The `legacy` directory contains a few standalone exercises I worked on in the past. 
The `estudos-YYYY/YY` directory will contain my current exercises.

# Python Basics — Examples and When to Use Them

## 1. Data Types

Choose a data type based on what the value represents and how you plan to use it.

| Type | Example | When to use it |
| --- | --- | --- |
| Integer (`int`) | `attempts = 3` | Count whole quantities, such as attempts or files. |
| Float (`float`) | `temperature = 21.5` | Store measurements that can have a fractional part. |
| String (`str`) | `filename = "report.txt"` | Store text, such as names, messages, or file paths. |
| List (`list`) | `tasks = ["read", "practice"]` | Keep items in order and add, remove, or replace them as needed. |
| Tuple (`tuple`) | `position = (10, 20)` | Group values whose positions have a fixed meaning, such as `x` and `y` coordinates. |
| Dictionary (`dict`) | `user = {"name": "Ana", "age": 20}` | Look up values by a key, such as `user["name"]`. |
| Set (`set`) | `unique_ids = {10, 20, 30}` | Keep unique values or quickly check whether a value is present. Use `set()` for an empty set. |
| Boolean (`bool`) | `is_ready = True` | Track a yes-or-no state using `True` or `False`. |
| Complex (`complex`) | `signal = 4 + 3j` | Work with real and imaginary parts in calculations such as signal analysis. |

## 2. Operators

### Arithmetic

Use arithmetic operators to calculate totals, divide quantities, or find leftovers.

| Operator | Example | When to use it |
| --- | --- | --- |
| `+` | `10 + 3` → `13` | Add quantities. |
| `-` | `10 - 3` → `7` | Find a difference or subtract from a balance. |
| `*` | `10 * 3` → `30` | Multiply a unit price by a quantity. |
| `/` | `10 / 4` → `2.5` | Divide and keep the fractional part. |
| `//` | `10 // 4` → `2` | Count how many complete groups of four fit into ten. |
| `%` | `10 % 4` → `2` | Find what is left after grouping, or check if a number is even with `number % 2 == 0`. |
| `**` | `2 ** 3` → `8` | Raise a number to a power. |

### Assignment

Use `=` to give a variable a value. Use augmented assignment to update a counter, balance, or running total. Each example below starts with `total = 10`.

| Operator | Example | When to use it |
| --- | --- | --- |
| `=` | `total = 10` | Set an initial value. |
| `+=` | `total += 3` → `13` | Add to a running total. |
| `-=` | `total -= 3` → `7` | Subtract from a balance. |
| `*=` | `total *= 3` → `30` | Scale the current value. |
| `/=` | `total /= 4` → `2.5` | Divide the current value and keep the fractional part. |
| `//=` | `total //= 4` → `2` | Replace a count with the number of complete groups. |
| `%=` | `total %= 4` → `2` | Keep only the remainder. |
| `**=` | `total **= 2` → `100` | Raise the current value to a power and store the result. |

### Comparison

Use comparisons when a decision depends on how two values relate. Each expression below evaluates to `True`.

| Operator | Example | When to use it |
| --- | --- | --- |
| `==` | `status == "ready"` | Check for an exact match. |
| `!=` | `status != "ready"` | Check for a different value. |
| `>` | `temperature > 30` | Check whether a value exceeds a limit. |
| `<` | `stock < 5` | Check whether a value falls below a threshold. |
| `>=` | `score >= 70` | Check whether a value meets or exceeds a minimum. |
| `<=` | `weight <= 20` | Check whether a value stays within a maximum. |

The result depends on the variable values. For example, with `score = 70`, `score >= 70` evaluates to `True`.

### Logical, Membership, and Identity

| Operator | Example | When to use it |
| --- | --- | --- |
| `and` | `age >= 18 and has_ticket` | Require both conditions. |
| `or` | `is_admin or is_owner` | Accept either condition or both. |
| `not` | `not is_ready` | Reverse a condition. |
| `in` | `"Python" in topics` | Check whether a collection contains an item. In a dictionary, it checks the keys. |
| `not in` | `"Python" not in topics` | Check whether an item is absent. |
| `is` | `result is None` | Check whether a reference points to a specific object, such as `None`. |
| `is not` | `result is not None` | Check whether a reference points to a different object. |

### Bitwise

Use bitwise operators when individual bits carry information, such as flags stored in an integer.

| Operator | Example | When to use it |
| --- | --- | --- |
| `&` | `6 & 3` → `2` | Keep the bits that are set in both values. |
| `\|` | `6 \| 3` → `7` | Combine bits that are set in either value. |
| `^` | `6 ^ 3` → `5` | Find bits that differ or toggle selected bits. |
| `~` | `~6` → `-7` | Invert the bits of an integer. |
| `<<` | `6 << 1` → `12` | Move bits to higher positions. |
| `>>` | `6 >> 1` → `3` | Move bits to lower positions. |

### Operator Precedence

Use parentheses when you want to control how an expression is grouped or make the calculation easier to read.

```python
print(2 + 3 * 4)    # 14
print((2 + 3) * 4)  # 20
```

## 3. Conditional Statements

- **`if`** runs a block only when a condition is true. Use it for an optional action, such as showing a low-stock warning.
- **`else`** provides a fallback. Use it when one of two actions should happen, such as accepting or rejecting a ticket.
- **`elif`** checks another condition when the earlier conditions were false. Use it for multiple outcomes. Python runs the first matching block.

```python
score = 85

if score >= 90:
    print("Excellent")
elif score >= 70:
    print("Passed")
else:
    print("Try again")
```

**Combine conditions** when one decision depends on multiple checks.

```python
age = 20
has_ticket = True

if age >= 18 and has_ticket:
    print("You can enter.")
```

**Nest conditions** when a second decision only makes sense inside the first, such as choosing a page after someone signs in.

```python
is_logged_in = True
is_admin = False

if is_logged_in:
    if is_admin:
        print("Admin dashboard")
    else:
        print("User dashboard")
```

## 4. Loops

### `for`

Use `for` to do something once for each item in a collection.

```python
for task in ["read", "practice"]:
    print(task)
```

### `range()`

Use `range()` when you need a sequence of integers or want to repeat an action a fixed number of times. The stop value is excluded.

```python
for attempt in range(1, 4):
    print(attempt)  # Prints 1, 2, and 3 on separate lines
```

### `while`

Use `while` when repetition depends on a condition, such as a countdown. Update the value that controls the condition so the loop can finish.

```python
seconds = 3

while seconds > 0:
    print(seconds)
    seconds -= 1
```

### `pass`, `continue`, and `break`

These examples use the same condition so you can compare what happens when the number is `2`.

```python
# Use pass as a placeholder when a block needs a statement.
for number in [1, 2, 3]:
    if number == 2:
        pass
    print(number)  # Prints 1, 2, and 3

# Use continue to skip an item and keep processing the others.
for number in [1, 2, 3]:
    if number == 2:
        continue
    print(number)  # Prints 1 and 3

# Use break to stop the loop early, such as when a search finds a match.
for number in [1, 2, 3]:
    if number == 2:
        break
    print(number)  # Prints 1
```

### `enumerate()`

Use `enumerate()` when you need both the item and its position. Counting starts at `0` by default. Use `start=1` for a numbered list.

```python
tasks = ["Read", "Practice"]

for position, task in enumerate(tasks, start=1):
    print(f"{position}. {task}")
```

### Nested Loops

Use a loop inside another loop when you need to process every combination, such as each row and column of a grid.

```python
for row in range(1, 3):
    for column in range(1, 3):
        print(row, column)
```