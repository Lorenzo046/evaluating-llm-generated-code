Here is a Python script that solves the problem:

```python
from typing import List

def parse_music(music_string: str) -> List[int]:
    notes = music_string.split()
    beats = []
    for note in notes:
        if note == 'o':
            beats.append(4)
        elif note == 'o|':
            beats.append(2)
        elif note == '.|':
            beats.append(1)
    return beats

print(parse_music('o o| .| o| o| .| .| .| .| o o'))  # Output: [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
```

This script splits the input string into a list of notes. It then iterates over each note, checking the legend to determine how many beats it lasts and appends this to the `beats` list. Finally, it returns the `beats` list.
