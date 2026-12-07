class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i:[] for i in range(numCourses)}
        for crs,pre in prerequisites:
            preMap[crs].append(pre)
        
        # visitSEt = all courses along current dfs path
        visitSet = set()
        def dfs(crs):
            if crs in visitSet:
                return False
            if preMap[crs] == []: # no preRequisties
                return True
            visitSet.add(crs) # add it as visited
            for pre in preMap[crs]:
                if not dfs(pre): 
                    return False
            visitSet.remove(crs) #remove it since it's good
            preMap[crs] = [] #if we ever run dfs again, we can execute the condition
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False

        return True