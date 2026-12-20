class Solution:
    def countSubstrings(self, s: str) -> int:
        self.total_palindromes = 0

        for index in range(len(s)):
            self.recurse(s,index,index,index-1,index+1)
            self.recurse(s,index,index+1,index-1,index+2)

        return self.total_palindromes


    def recurse(self,string,left_index,right_index,left_pointer,right_pointer):
        current_string = string[left_index]
        if left_index != right_index: # even string
            if right_index <= len(string)-1 and string[left_index] == string[right_index]:
                current_string = current_string + string[right_index]
            else:
                return
    
        self.total_palindromes += 1
        while left_pointer >= 0 and right_pointer < len(string):
            
            if string[left_pointer] != string[right_pointer]:
                return
            left_pointer -= 1
            right_pointer += 1
            self.total_palindromes += 1
        
        



