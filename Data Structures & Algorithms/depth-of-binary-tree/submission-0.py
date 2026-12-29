# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0;
        
        def calc_depth(node, max_d):
            if not node:
                return max_d
            
            return max(calc_depth(node.left, max_d + 1), calc_depth(node.right, max_d + 1))

        return calc_depth(root, 0)

        