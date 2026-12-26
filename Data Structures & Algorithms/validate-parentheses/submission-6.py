class Solution:
    def isValid(self, s: str) -> bool:
        lt = []
        openers = {'(', '{', '['}
        closed_dic = {')':'(', '}': '{' , ']': '[' } 

        for char in s:
            if char in openers:
                lt.append(char)
            elif not lt:
                return False
            elif char in closed_dic and closed_dic[char] == lt[-1]:
                lt.pop()
            else:
                return False
        if lt:
            return False
        return True