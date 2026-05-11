class Solution:
    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#" + s
        print(encoded)
        return encoded

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        
        result = []
        i = 0
        while i < len(s):
            delimiter_pos = s.find("#", i)
            count = int(s[i:delimiter_pos])
            result.append(s[delimiter_pos+1:delimiter_pos+1+count])
            i = delimiter_pos + 1 + count
        return result
        