class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

if __name__ == '__main__':
    trie = Trie()
    
    words_to_insert = ["apple", "app", "apricot", "banana", "bat", "ball"]
    for word in words_to_insert:
        trie.insert(word)
        
    print("--- Trie Data Structure ---")
    
    print("Search for 'app':", trie.search("app"))
    print("Search for 'apple':", trie.search("apple"))
    print("Search for 'apples':", trie.search("apples"))
    print("Search for 'bat':", trie.search("bat"))
    
    print("\n--- Prefix Searching ---")
    print("Starts with 'ap':", trie.starts_with("ap"))
    print("Starts with 'ban':", trie.starts_with("ban"))
    print("Starts with 'ba'':", trie.starts_with("ba"))
    print("Starts with 'z':", trie.starts_with("z"))
    print("-" * 20)

