from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        closetoOpen = {')' : '(', '}' : '{', ']' : '['} 
        stack = []
        # for every character in the string
        for i in s:
            # check if said character is a closing bracket 
            if i in closetoOpen:
                # if our stack isn't empty and the last element in the stack is the corresponding open bracket 
                if (stack and stack[-1] == closetoOpen[i]):
                    # pop the opening element
                    stack.pop()
                else: # if we don't have a matching open bracket in the stack
                    return False
            # exiting this block / i is definitely not a closed bracket
            # so we have the alternative: we have an open bracket and we add it to the stack
            else:
            
                stack.append(i)
        return not stack










        # scratch

        #for every character in the string 
        # create a stack of whatever is in the string
        # start popping elements
        # we can never start with a closed bracket, unless it is the only bracket in the string
        # we can have as many opening parentheses in a row as we want as long as we are          closing   them afterwards 
        # if another parenthesis comes after an open one, it either has to be a closed one of the same kind or an open one of a different kind
        # we are always removing from the top of the stack / end of the list because if we remove one set of brackets, then we only have the next set of outer and inner (which should be of matching types, ie we should get a closed and then an open (of the same kind), in that sequence
                


            
                
        

        
            # check for an open bracket
            
                # if open bracket found
                
        







    

                    


        




        
        