class WordDictionary:

    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        current = self.root
        for char in word:
            if char not in current:
                current[char] = {}
            current = current[char]
        current["end"] = True

    def search(self, word: str) -> bool:
        def dfs(index,current):
            if len(word) == index:
                return "end" in current
            char = word[index]
            if char != ".":
                if char not in current:
                    return False
                return dfs(index+1,current[char])
            for character in current:
                if character != "end" and dfs(index+1,current[character]):
                    return True
            return False
        return dfs(0,self.root)
