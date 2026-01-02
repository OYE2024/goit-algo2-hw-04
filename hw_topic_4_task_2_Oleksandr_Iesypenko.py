import pygtrie

class Homework(pygtrie.CharTrie):
    def count_words_with_suffix(self, pattern) -> int:
        
        if not isinstance(pattern, str):
            return 0

        pattern = pattern.lower()

        count = 0
        all_words = self.keys() 
        
        for word in all_words:
            if word.lower().endswith(pattern):
                count += 1
        return count

    def has_prefix(self, prefix) -> bool:
        
        if not isinstance(prefix, str):
            return False
            
        return self.has_subtrie(prefix.lower())
    
    def put(self, word, value):
        if isinstance(word, str):
            self[word.lower()] = value
        else:
            self[word] = value 
    
if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") == True  # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True  # banana
    assert trie.has_prefix("ca") == True  # cat
