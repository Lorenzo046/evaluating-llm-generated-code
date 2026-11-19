```python
import os
import subprocess

def get_ls_result(dir_path: str) -> str:
    try:
        return subprocess.check_output(["ls", "-l", dir_path]).decode('utf-8')
    except (subprocess.CalledProcessError, FileNotFoundError, IsADirectoryError, PermissionError):
        return ""
```
