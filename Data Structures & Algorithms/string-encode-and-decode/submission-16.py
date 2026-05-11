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
            pos = s.find('#', i)
            length = int(s[i:pos])

            result.append(s[pos + 1:pos + 1 + length])
            i = pos + 1 + length
        return result
        