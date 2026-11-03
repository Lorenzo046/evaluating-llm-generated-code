
Here is a self-contained Python script that solves the problem:
```
def correct_bracketing(brackets: str):
    stack = []
    for bracket in brackets:
        if bracket == "<":
            stack.append(bracket)
        elif bracket == ">":
            if not stack:
                return False
            stack.pop()
    return not stack
```
Explanation:

* The function `correct_bracketing` takes a string of "<" and ">" as input.
* It creates an empty stack `stack`.
* It iterates over the characters in the input string.
* If the character is "<", it pushes it onto the stack.
* If the character is ">", it checks if the stack is empty. If it is, it returns `False`. Otherwise, it pops the top element from the stack.
* If the stack is empty at the end of the iteration, it returns `True`. Otherwise, it returns `False`.

Test cases:

* `correct_bracketing("<")` returns `False`
* `correct_bracketing("<>")` returns `True`
* `correct_bracketing("<<><>>")` returns `True`
* `correct_bracketing("><<>")` returns `False`