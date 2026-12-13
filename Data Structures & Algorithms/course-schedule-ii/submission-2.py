class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        self.node_mappings = {}
        self.missing_courses = set()
        self.end_output = []
        for index in range(len(prerequisites)):
            a = prerequisites[index][0]
            b = prerequisites[index][1]
            if a in self.node_mappings:
                self.node_mappings[a].append(b)
            else:
                self.node_mappings[a] = [b]
        
        for index in range(numCourses):
            self.missing_courses.add(index)

        while len(self.node_mappings) > 0:
            self.taken_courses = set()
            first_course = next(iter(self.node_mappings))
            output = self.dfs(first_course)
            if output == False:
                return []
        
        for course in self.missing_courses:
            self.end_output.append(course)

        return self.end_output
        
    
    def dfs(self,course_a) -> bool:
        if course_a in self.taken_courses:
            return False
        
        self.taken_courses.add(course_a)
        
        if course_a in self.node_mappings:
            output = True
            for prereq in self.node_mappings[course_a]:
                new_output = self.dfs(prereq)
                if new_output == False:
                    output = False
                    return False
                
            if output:
                self.taken_courses.remove(course_a)
                self.node_mappings.pop(course_a)
                if course_a in self.missing_courses:
                    self.missing_courses.remove(course_a)
                    self.end_output.append(course_a)
            else:
                return False

        else:
            self.taken_courses.remove(course_a)
            if course_a in self.missing_courses:
                self.missing_courses.remove(course_a)
                self.end_output.append(course_a)
    
        return True


        

        



            

                