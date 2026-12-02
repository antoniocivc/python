# Python Conditional Statements

Conditional statements let your program choose which code to run based on a condition. Python uses `if`, `elif`, and `else` to define those choices.

## 1. `if`

Runs an indented block when the condition is true.

```python
age = 20

if age >= 18:
    print("You are an adult.")
```

## 2. `if` and `else`

Use `else` to run a different block when the `if` condition is false.

```python
temperature = 15

if temperature >= 25:
    print("It's warm outside.")
else:
    print("It's cool outside.")
```

## 3. `if`, `elif`, and `else`

Use `elif` to check additional conditions. Python checks them from top to bottom and runs the first matching block. If none match, it runs the `else` block when one is present.

```python
score = 85

if score >= 90:
    print("Grade A")
elif score >= 80:
    print("Grade B")
elif score >= 70:
    print("Grade C")
else:
    print("Below grade C")
```

## 4. Combining Conditions

Use `and` when both conditions must be true, `or` when at least one must be true, and `not` to reverse a condition.

```python
age = 20
has_ticket = True

if age >= 18 and has_ticket:
    print("You can enter.")
else:
    print("You must be at least 18 and have a ticket.")
```

## 5. Nested Conditions

Place one `if` inside another to check a condition only after the outer condition is true.

```python
is_logged_in = True
is_admin = False

if is_logged_in:
    if is_admin:
        print("Welcome to the admin dashboard.")
    else:
        print("Welcome to your account.")
else:
    print("Please sign in.")
```

Each `if`, `elif`, and `else` line ends with a colon (`:`). Indent its block by four spaces.