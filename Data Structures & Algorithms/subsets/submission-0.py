class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            subset.append(nums[i])
            dfs(i+1)
            subset.pop()
            dfs(i+1)
        dfs(0)
        return res


    # Visual: decision tree for nums = [1, 2, 3]
    #
    # dfs(0)  subset=[]
    # |
    # +-- include 1 --> [1]                 dfs(1)
    # |   |
    # |   +-- include 2 --> [1,2]           dfs(2)
    # |   |   +-- include 3 --> [1,2,3]  leaf -> res
    # |   |   +-- skip 3    --> [1,2]    leaf -> res
    # |   |
    # |   +-- skip 2    --> [1]             dfs(2)
    # |       +-- include 3 --> [1,3]    leaf -> res
    # |       +-- skip 3    --> [1]      leaf -> res
    # |
    # +-- skip 1    --> []                dfs(1)
    #    +-- include 2 --> [2]             dfs(2)
    #   |   +-- include 3 --> [2,3]    leaf -> res
    #   |   +-- skip 3    --> [2]      leaf -> res
    #   +-- skip 2    --> []              dfs(2)
    #       +-- include 3 --> [3]        leaf -> res
    #       +-- skip 3    --> []       leaf -> res
    #
    # Leaves in order (2^3 = 8 subsets):
    # res = [[1,2,3], [1,2], [1,3], [1], [2,3], [2], [3], []]