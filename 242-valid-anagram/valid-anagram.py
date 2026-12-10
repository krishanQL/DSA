class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        new_s=sorted(s)
        new_t=sorted(t)

        if len(s)!=len(t):
            return False
        if new_s == new_t:
            return True
        else:
            return False
 

        