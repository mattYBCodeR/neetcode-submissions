class Solution:

    def encode(self, strs: List[str]) -> str:
        str = []
        for i in range(len(strs)):
            s = strs[i] + '#:'
            str.append(s)

        return "".join(str) 
        

    def decode(self, s: str) -> List[str]:
        decoded = s.split('#:')
        return decoded[:len(decoded) - 1]
        
