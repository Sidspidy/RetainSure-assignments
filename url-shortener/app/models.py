# TODO: Implement your data models here
# Consider what data structures you'll need for:
# - Storing URL mappings
# - Tracking click counts
# - Managing URL metadata

from datetime import datetime

# In-memory storage
url_store = {}
click_tracker = {}

class URLMapping:
    def __init__(self, original_url, short_code):
        self.original_url = original_url
        self.short_code = short_code
        self.created_at = datetime.utcnow()
        self.clicks = 0

    def to_dict(self):
        return {
            "url": self.original_url,
            "short_code": self.short_code,
            "created_at": self.created_at.isoformat(),
            "clicks": self.clicks,
        }
