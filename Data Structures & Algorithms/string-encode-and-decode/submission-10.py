class Solution:

    def encode(self, strs: List[str]) -> str:
        s = list()
        for string in strs:
            s.append(str(len(string)) + "#" + string)
        
        return "".join(s)

    def decode(self, s: str) -> List[str]:
        strs = list()
        i = 0
        while i < len(s):    
            j = i
            wordLen = list()
            while s[j].isdigit():
                wordLen.append(s[j])
                j += 1
            strs.append(s[j + 1:j + int("".join(wordLen)) + 1])
            i = j + int("".join(wordLen)) + 1
        
        return strs