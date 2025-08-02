# TODO: Implement utility functions here
# Consider functions for:
# - Generating short codes
# - Validating URLs
# - Any other helper functions you need

import random
import string
import re

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def is_valid_url(url):
    regex = re.compile(
        r'^(http|https)://'  # protocol
        r'[\w.-]+'           # domain
        r'(\.[\w.-]+)+'      # TLD
        r'(:\d+)?'           # optional port
        r'(/[^\s]*)?$',      # path
        re.IGNORECASE
    )
    return re.match(regex, url) is not None
