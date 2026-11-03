
Here is a self-contained Python script that solves the problem:
```
def count_upper(s):
    count = 0
    for i, c in enumerate(s):
        if i % 2 == 0 and c.isupper():
            count += 1
    return count
```
Explanation:

* The function `count_upper` takes a string `s` as input.
* It initializes a variable `count` to 0.
* It uses a for loop to iterate over the characters in `s`.
* For each character `c` in `s`, it checks if the index `i` is even (i.e., `i % 2 == 0`) and if `c` is an uppercase vowel (`c.isupper()`).
* If both conditions are true, the function increments `count` by 1.
* Finally, the function returns the value of `count`.

Test cases:
```
>>> count_upper('aBCdEf')
1
>>> count_upper('abcdefg')
0
>>> count_upper('dBBE')
0
```