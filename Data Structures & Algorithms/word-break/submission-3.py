class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        self.word_set = set()
        self.cache = {}
        for word in wordDict:
            self.word_set.add(word)
        
        output = self.recurse(s,0,0)
        return output
    
    def recurse(self,string,left,right):

        while left < len(string):
            if left in self.cache:
                return self.cache[left]
            
            if right == len(string):
                self.cache[left] = False
                return False
            if not (string[left:right+1] in self.word_set):
                right += 1 
            else:
                output = self.recurse(string,right+1,right+1)
                if output == True:
                    self.cache[left] = True
                    return True
                right += 1

        self.cache[left] = True
        return True
        

        