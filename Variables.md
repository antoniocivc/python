# Python Variables

A variable is a name that refers to a value. Use variables to give values meaningful names, reuse them in different parts of your code, or keep track of information that changes as your program runs.

## 1. Assigning a Value

Use `=` to assign a value to a variable. Here, `language` refers to the string `"Python"`.

```python
language = "Python"
print(language)  # Python
```

## 2. Updating a Variable

Assign a new value to an existing name when the information changes. For example, update a counter after each attempt.

```python
attempts = 0
attempts = attempts + 1

print(attempts)  # 1
```

Python evaluates `attempts + 1` using the current value and then assigns the result back to `attempts`. You can also write this as `attempts += 1`.

## 3. Variables and Data Types

You can assign values without declaring their types first. Python determines the type from the value. Use `type()` to inspect it while learning or debugging.

```python
name = "Ana"      # str
age = 20          # int
height = 1.65    # float
is_student = True  # bool

print(type(age))  # <class 'int'>
```

## 4. Naming Variables

- Use descriptive names like `total_price` or `file_count`.
- Use lowercase letters and underscores to separate words. This convention is called `snake_case`.
- Start with a letter or an underscore. Digits can appear after the first character.
- Remember that names are case-sensitive. `score` and `Score` are two different names.
- Avoid Python keywords like `for` and `if`, and choose names that leave built-ins like `list` and `print` available.

## 5. Using Variables in Calculations

Give each input a name so the calculation is easy to understand. Here, `total_price` stores the result for later use.

```python
unit_price = 12.50
quantity = 3
total_price = unit_price * quantity

print(f"Total: ${total_price:.2f}")  # Total: $37.50
```

Assign a variable before reading it. For example, `print(total_price)` raises a `NameError` if `total_price` has never been assigned.