class PrefixTree:

    def __init__(self):
        self.root = {}
        
    def insert(self, word: str) -> None:
        current = self.root
        for char in word:
            if not char in current:
                current[char] = {}
            current = current[char]
        current["end"] = True

    def search(self, word: str) -> bool:
        current = self.root
        for char in word:
            if not char in current:
                return False
            current = current[char]
        return "end" in current

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for char in prefix:
            if not char in current:
                return False
            current = current[char]
        return True        
        