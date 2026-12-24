class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        chars_count = Counter(chars)
        answer = 0

        for word in words:
            word_count = Counter(word)
            is_valid = True

            for char in word_count:
                if word_count[char] > chars_count.get(char, 0):
                    is_valid = False
                    break

            if is_valid:
                answer += len(word)

        return answer