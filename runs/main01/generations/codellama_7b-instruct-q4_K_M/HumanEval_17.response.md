
Here is a self-contained Python script that solves the problem:
```
from typing import List

def parse_music(music_string: str) -> List[int]:
    """ Input to this function is a string representing musical notes in a special ASCII format.
    Your task is to parse this string and return list of integers corresponding to how many beats does each
    not last.

    Here is a legend:
    'o' - whole note, lasts four beats
    'o|' - half note, lasts two beats
    '.|' - quater note, lasts one beat

    >>> parse_music('o o| .| o| o| .| .| .| .| o o')
    [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
    """

    notes = music_string.split('|')
    beats = [4, 2, 1]
    parsed_music = []

    for note in notes:
        if note == 'o':
            parsed_music.append(beats[0])
        elif note == 'o|':
            parsed_music.append(beats[1])
        elif note == '.|':
            parsed_music.append(beats[2])
        else:
            raise ValueError(f'Invalid note: {note}')

    return parsed_music
```
This script defines a function `parse_music` that takes a string representing musical notes in a special ASCII format as input. The function splits the input string into individual notes using the `'|'` character as a delimiter. It then uses a dictionary to map each note to its corresponding beat length. The function then iterates over the notes and appends the corresponding beat length to a list. Finally, the function returns the list of beat lengths.

The script also includes a test case to demonstrate the function's behavior. The test case passes the input string `'o o| .| o| o| .| .| .| .| o o'` to the function and checks that the output is the expected list `[4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]`.