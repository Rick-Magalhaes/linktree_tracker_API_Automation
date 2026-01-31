from urllib.parse import urlparse

def normalizar_linktree(url):
    p = urlparse(url)
    return f"https://linktr.ee{p.path.rstrip('/')}"