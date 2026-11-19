```python
import json
import yaml
from yaml import Loader

def yaml_to_json(yaml_file_path: str) -> str:
    try:
        with open(yaml_file_path, 'r') as file:
            yaml_content = yaml.load(file, Loader=Loader)
        json_content = json.dumps(yaml_content)
        return json_content
    except FileNotFoundError:
        return "Error: File not found."
    except yaml.YAMLError as e:
        return f"Error: Invalid YAML content. {str(e)}"
    except Exception as e:
        return f"Error: Unable to convert YAML to JSON. {str(e)}"
```
