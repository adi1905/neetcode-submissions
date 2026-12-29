class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        
        if not node.is_end_of_word:
            node.is_end_of_word = True

    def search(self, word: str) -> bool:
        node = self.root

        for char in word:
            if not char in node.children:
                return False
            node = node.children[char]
        
        if not node.is_end_of_word:
            return False
        return True

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if not char in node.children:
                return False
            node = node.children[char]
        return True
        