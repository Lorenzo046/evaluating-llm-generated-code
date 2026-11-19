```python
def get_target_for_redirect(target: str, domain: str) -> str:
    if domain in target:
        return target
    else:
        return 'https://' + domain
```
