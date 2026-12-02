# Python `while` Loops

A `while` loop repeats a block of code as long as its condition is true. Python checks the condition **before** each iteration. If the condition is false from the start, the loop runs zero times.

## 1. Basic Example

```python
count = 1

while count <= 3:
    print(count)
    count += 1

# Output
# 1
# 2
# 3
```

1. `count = 1` sets the starting value.
2. `count <= 3` determines whether the loop runs.
3. `print(count)` displays the current value.
4. `count += 1` increases the value before Python checks the condition again.
5. When `count` reaches `4`, the condition becomes false and the loop ends.

The `while` line ends with a colon (`:`). Indent the loop body by four spaces.

## 2. When to Use `while`

Use `while` when repetition depends on a condition, such as waiting for valid input. Use `for` when you want to process each item in a collection or repeat an action a fixed number of times.

```python
answer = ""

while answer != "yes":
    answer = input("Type 'yes' to continue: ").strip().lower()

print("Continuing...")
```

The number of prompts depends on what the user types. `.strip()` removes surrounding spaces, and `.lower()` lets inputs like `YES` match `"yes"`.

## 3. Stopping with `break`

Use `break` when the decision to exit happens inside the loop. `while True` keeps repeating until execution reaches `break` or otherwise leaves the loop.

```python
while True:
    command = input("Enter a command or type 'quit': ").strip().lower()

    if command == "quit":
        break

    print(f"You entered {command}")

print("Goodbye!")
```

## 4. Skipping an Iteration with `continue`

Use `continue` to skip the rest of the current iteration and return to the condition check.

```python
number = 0

while number < 4:
    number += 1

    if number == 2:
        continue

    print(number)  # Prints 1, 3, and 4 on separate lines
```

Update the counter before `continue`. If the update were below it, `number` would stay at `2` and the loop would keep skipping the update.