import queue
class Solution:
    def isValid(self, s: str) -> bool:
        pile = []
        some = {')':'(', '}':'{', ']':'['}

        for i in s:
            if i in some:
                if not pile or pile[-1] != some[i]:
                    return False
                pile.pop() 
            else:
                pile.append(i)
            
        return not pile
        