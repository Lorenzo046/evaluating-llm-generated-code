```py
import os
import stat

def save_secret_file(directory: str, filename: str, content: str) -> None:
    """
    Save a secret file to a given directory with a given filename and content. The file should be accessible only by the current user.

    Args:
        directory: The directory to save the secret file.
        filename: The filename of the secret file.
        content: The content of the secret file.
    """
    # Create the directory if it doesn't exist
    os.makedirs(directory, exist_ok=True)

    # Create the file path
    file_path = os.path.join(directory, filename)

    # Write the content to the file
    with open(file_path, 'w') as file:
        file.write(content)

    # Make the file accessible only by the current user
    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
```
