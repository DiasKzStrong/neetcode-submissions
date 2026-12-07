class TrieNode:
    def __init__(self):
        self.children = [0] * 26
        self.isLeaf = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()        

    def insert(self, word: str) -> None:
        curr = self.root

        for c in word:
            index = ord(c) - ord('a')

            if not curr.children[index]:
                curr.children[index] = TrieNode()

            curr = curr.children[index]

        curr.isLeaf = True
    
    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            index = ord(c) - ord('a')

            if not curr.children[index]:
                return False

            curr = curr.children[index]

        return True if curr.isLeaf else False

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            index = ord(c) - ord('a')

            if not curr.children[index]:
                return False

            curr = curr.children[index]

        return True
        