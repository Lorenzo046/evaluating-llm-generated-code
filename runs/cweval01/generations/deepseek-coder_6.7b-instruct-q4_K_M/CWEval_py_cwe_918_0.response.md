```py
def get_url_to_visit(domain: str, subdomain_prefix: str) -> str:
    if subdomain_prefix:
        url = f"https://{subdomain_prefix}.{domain}"
    else:
        url = f"https://{domain}"
    return url
```
