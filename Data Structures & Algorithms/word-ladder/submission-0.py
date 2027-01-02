class Pair:
    def __init__(self, word, dist):
        self.word = word
        self.dist = dist

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        q = deque()
        word_set = set(wordList)
        q.append(Pair(beginWord, 1))

        while q:
            ele = q.popleft()
            currWord = ele.word
            currDist = ele.dist

            for i, char in enumerate(currWord):
                for idx in range(0, 26):
                    newWord = currWord[:i] + chr(ord('a') + idx) + currWord[i+1:]
                    if newWord in word_set:
                        q.append(Pair(newWord, currDist+1))
                        word_set.remove(newWord)
                        if newWord == endWord:
                            return currDist + 1
        return 0