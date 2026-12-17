# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # traverse down until find a node of same value as subroot
        # then check if it's is subtree
        # go back to root - if it's subtree then return True, if it's not subtree then we continue traversing down (even the ones that we have visited) to see if it's subtree
        def isSameTree(p, q) -> bool:
            if not p and q or not q and p:
                return False
            if not p and not q:
                return True
            return p.val == q.val and isSameTree(p.left, q.left) and isSameTree(p.right, q.right)

        if not root:
            return False
        
        if root.val == subRoot.val:
            return isSameTree(root, subRoot)
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
