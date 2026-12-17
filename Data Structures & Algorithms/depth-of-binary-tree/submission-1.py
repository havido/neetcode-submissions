# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # we kinda have to traverse through entire tree to see all possible branches so has to be at least O(n)
        # so we traverse through the tree, with each traverse/recursion we increment depth by 1, something like, return maxDepth(root.left) + 1?
        # but then how would we track maxDepth, should we make a helper function that's actually recursive like helper(self, root, maxSoFar) -> int, and maxDepth only call this helper?
        # actually only return max(left, right) + 1 for root

        # traverse order: left, right, root

        if not root:
            return 0

        return max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1