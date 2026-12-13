class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:        
        self.course_mappings = {}
        for index in range(len(prerequisites)):
            mapping = prerequisites[index]
            course_a = mapping[0]
            course_b = mapping[1]
            if course_a in self.course_mappings:
                self.course_mappings[course_a].append(course_b)
            else:
                self.course_mappings[course_a] = [course_b]
        
        while len(self.course_mappings) > 0:
            self.path = set()
            course_a = next(iter(self.course_mappings))
            output = self.dfs(course_a)
            if output == False:
                return False
        
        return True


    def dfs(self,a) -> bool:
        if a in self.path:
            return False
        
        self.path.add(a)

        if a in self.course_mappings: # it has a pre-req
            output = True
            for course in self.course_mappings[a]:
                new_output = self.dfs(course)
                if new_output == False:
                    output = False
                    return False
            if output:
                self.path.remove(a)
                self.course_mappings.pop(a)
            else:
                return False
            
        else: # it doesnt have a pre_req
            self.path.remove(a)
    
        return True