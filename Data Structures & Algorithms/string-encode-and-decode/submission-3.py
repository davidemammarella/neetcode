class Solution:

    def encode(self, strs: List[str]) -> str:
        out = []
        for st in strs:
            out.append(str(len(st)))
            out.append("#")
            out.append(st)
        return "".join(out)

    def decode(self, s: str) -> List[str]:
        out = []
        i = 0
        while i < len(s):
            start = i
            while s[i] != "#":
                i += 1
            end = i
            length = int(s[start:end])
            word_end = end+1+length
            word = s[end+1:word_end]
            out.append(word)
            i = word_end
        return out