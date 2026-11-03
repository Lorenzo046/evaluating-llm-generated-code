```
python
def move_one_ball(arr):
    if not arr:
        return True
    
    n = len(arr)
    shift_count = 0
    
    for i in range(1, n):
        if arr[i] < arr[i - 1]:
            shift_count += 1
            start_index = i
    
    if shift_count == 0:
        return True
    elif shift_count == 1 and arr[0] >= arr[-1]:
        return True
    else:
        return False
```