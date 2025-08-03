from threading import Lock
from datetime import datetime

class URLStore:
    def __init__(self):
        self.data = {}
        self.lock = Lock()

    def save(self, original_url, short_code):
        with self.lock:
            self.data[short_code] = {
                'url': original_url,
                'created_at': datetime.utcnow(),
                'clicks': 0
            }

    def get(self, short_code):
        return self.data.get(short_code)

    def increment_clicks(self, short_code):
        with self.lock:
            if short_code in self.data:
                self.data[short_code]['clicks'] += 1