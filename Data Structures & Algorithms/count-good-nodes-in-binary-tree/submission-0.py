# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0

        def goodNodesHelper(node, maxSoFar):
            global good

            if not node:
                return 0

            good = 1 if node.val >= maxSoFar else 0
            newMax = max(maxSoFar, node.val)
            
            return good + goodNodesHelper(node.left, newMax) + goodNodesHelper(node.right, newMax)

        return goodNodesHelper(root, root.val)