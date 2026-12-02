# Python `for` Loops

Use a `for` loop to repeat an action for each item in an iterable, such as a list, a string, or a range of numbers.

## 1. Looping Through Items

On each iteration, Python assigns the next item to the loop variable. Here, `topic` takes each value from the `topics` list in order.

```python
topics = ["Python", "Linux", "Networking"]

for topic in topics:
    print(topic)
```

End the `for` line with a colon (`:`) and indent the loop body by four spaces.

## 2. Repeating with `range()`

Use `range()` to loop through a sequence of integers or repeat an action a fixed number of times. `range(1, 4)` starts at `1` and stops before `4`.

```python
for number in range(1, 4):
    print(number)  # Prints 1, 2, and 3 on separate lines
```

## 3. `pass`

Use `pass` as a placeholder when a block requires a statement and you plan to fill it in later. Execution continues with the next statement.

```python
for number in range(1, 4):
    if number == 2:
        pass  # Add special handling for 2 later
    print(number)  # Prints 1, 2, and 3
```

## 4. `continue`

Use `continue` to skip the rest of the current iteration and move on to the next item.

```python
for number in range(1, 4):
    if number == 2:
        continue
    print(number)  # Prints 1 and 3
```

## 5. `break`

Use `break` to exit a loop early, such as when a search finds a match. In nested loops, it exits the innermost loop that contains it.

```python
for number in range(1, 4):
    if number == 2:
        break
    print(number)  # Prints 1
```

## 6. `enumerate()`

Use `enumerate()` when you need both a counter and the current item. The counter starts at `0` by default. Set `start=1` to number items from `1`.

```python
topics = ["Python", "Linux", "Networking"]

for position, topic in enumerate(topics, start=1):
    print(position, topic)

# 1 Python
# 2 Linux
# 3 Networking
```

## 7. Nested `for` Loops

Use one `for` loop inside another to process combinations, such as each row and column in a grid. The inner loop runs for every item in the outer loop. Indent the inner loop body by four more spaces.

```python
for row in range(1, 3):
    for column in range(1, 3):
        print(row, column)

# 1 1
# 1 2
# 2 1
# 2 2
```