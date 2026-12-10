class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False
        
        current_s= s+s

        if goal in current_s:
            return True
        else:
            return False

        