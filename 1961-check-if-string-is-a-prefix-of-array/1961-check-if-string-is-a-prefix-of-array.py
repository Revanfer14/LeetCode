class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        w = ""
        
        for word in words:
            w += word
            if w == s:
                return True

        return False