# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # have to traverse through the tree to find p q and then return the root until both p's back-traverse and q's back-traverse point to the same node
        # but the subtree containing p could always be a lot longer than the subtree containing q so how do we even know which one to traverse
        # another way could be traverse to p, store all parents in a map
        # and then traverse to q, store all parents in a list, and go backwards to see the first one that's in p's map -> O(n) time and O(n) space

        # however, we have a BST, so we don't actually have to visit all nodes
        # observation, at any point, if p <= curr <= q, then curr is lowest common ancestor
        # else we only search the half of the tree that has both p and q

        if not root:    # this case cannot exist because p and q both exist in BST
            return root

        # traversal: root, conditional left/right
        if p.val <= root.val <= q.val or q.val <= root.val <= p.val:
            return root
        elif p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        else:
            return self.lowestCommonAncestor(root.right, p, q)