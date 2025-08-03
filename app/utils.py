import re
import string
import random

def is_valid_url(url: str) -> bool:
    regex = re.compile(
        r'^(http|https)://'
        r'(([A-Za-z0-9-]+\.)+[A-Za-z]{2,})'
        r'(:\d+)?'
        r'(/.*)?$'
    )
    return re.match(regex, url) is not None

def generate_short_code(length=6) -> str:
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))