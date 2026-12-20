class Solution:
    def numDecodings(self, s: str) -> int:
        self.cache = [-1] * len(s)
        return self.recurse(s,0)
    
    def recurse(self,string,index):
        if index == len(string):
            return 1
        
        if string[index] == "0":
            return 0

        if self.cache[index] != -1:
            return self.cache[index]
        
        total = self.recurse(string,index+1)
        if index + 1 < len(string):
            if 10 <= int(string[index:index+2]) <= 26:
                total += self.recurse(string, index+2)
        
        self.cache[index] = total
        return total