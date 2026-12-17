# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # at each level, put all children into list into queue - and a result list
        # when done, pop the first list out of queue and, for each list item, put all its children into a new list until the first list is done, that's when we put all next layer children into next list
        # the problem though is that there has to be 2 queue/list to keep track of. so it is O(n) time and O(n) space

        if not root:
            return []

        queue = deque()
        queue.append(root)
        res = []

        while queue:
            l = len(queue)
            temp = []
            for i in range(l):
                curr = queue.popleft()
                if curr:
                    temp.append(curr.val) 
                    if curr.left: 
                        queue.append(curr.left) 
                    if curr.right:
                        queue.append(curr.right) 
            res.append(temp)
        
        return res