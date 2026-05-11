# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def balanced_binary_tree_helper(node: TreeNode | None) -> int:
            if node is None:
                return 0
            
            left = balanced_binary_tree_helper(node.left)
            right = balanced_binary_tree_helper(node.right)
            
            if left == -1 or right == -1:
                return -1
            if abs(left - right) > 1:
                return -1
            
            return 1 + max(left, right)
        
        return balanced_binary_tree_helper(root) != -1