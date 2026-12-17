class Solution:
    def isValid(self, s: str) -> bool:
        # iterate thru str, if open paren: put in stack
        # if close paren: see if it matches stack top, if yes, pop stack top, if no, return false
        # at the end, if stack is empty, return true else return false

        stack = deque()

        for c in s:
            if c == '(' or c == '[' or c == '{':
                stack.append(c)
            else:
                if stack and ((stack[-1] == '(' and c == ')') or (stack[-1] == '[' and c == ']') or (stack[-1] == '{' and c == '}')):
                    stack.pop()
                else:
                    return False
        
        if stack:
            return False
        return True