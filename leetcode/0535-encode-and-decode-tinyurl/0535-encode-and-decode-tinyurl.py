import random
class Codec:
    def __init__(self):
        self.long_to_short = {}
        self.short_to_long = {}
        self.chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

    def encode(self, longUrl: str) -> str:
        if longUrl in self.long_to_short:
            return self.long_to_short[longUrl]
        
        while True:
            code = ''.join(random.choices(self.chars, k=6))
            short_url = code
            if short_url not in self.short_to_long:
                self.long_to_short[longUrl] = short_url
                self.short_to_long[short_url] = longUrl
                return short_url

    def decode(self, shortUrl: str) -> str:
        return self.short_to_long[shortUrl]