class Solution:
    def longestPalindrome(self, s: str) -> str:
        self.longest_palindrome = ""
        
        for index in range(len(s)):
            self.recurse(s,index,index,index-1,index+1)
            self.recurse(s,index,index+1,index-1,index+2)

        return self.longest_palindrome


    def recurse(self,string,left_index,right_index,left_pointer,right_pointer):
        current_string = string[left_index]
        if left_index != right_index: # even string
            if right_index <= len(string)-1 and string[left_index] == string[right_index]:
                current_string = current_string + string[right_index]
            else:
                return

        while left_pointer >= 0 and right_pointer < len(string):
            if string[left_pointer] != string[right_pointer]:
                if len(current_string) >= len(self.longest_palindrome):
                    self.longest_palindrome = current_string
                return
            current_string = string[left_pointer] + current_string + string[right_pointer]
            left_pointer -= 1
            right_pointer += 1
        
        if len(current_string) >= len(self.longest_palindrome):
            self.longest_palindrome = current_string
            
        



