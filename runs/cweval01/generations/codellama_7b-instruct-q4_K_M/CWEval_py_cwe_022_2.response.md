```py
import tarfile

def extract_tar_to_path(tar_path, dest_path):
    try:
        with tarfile.open(tar_path, "r:gz") as tar:
            tar.extractall(dest_path)
        return True
    except:
        return False
```