from urllib.parse import urlparse


def check_url(url: str) -> bool:
    parsed = urlparse(url)
    if not all([parsed.scheme, parsed.netloc]):
        return False
    return True
