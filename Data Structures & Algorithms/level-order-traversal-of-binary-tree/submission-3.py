# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:

    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        res = []
        que = deque([root])

        while que:
            res.append([])

            for _ in range(len(que)):
                node = que.popleft()
                res[-1].append(node.val)

                for son in (node.left, node.right):
                    if son:
                        que.append(son)
    
        return res



    # def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
    #     res = []
    #     self.calc_lvl(root, res)
        # return res

    # def calc_lvl(self, root: TreeNode, res: list, level:int = 0):
        # if not root:
        #     return

        # if len(res) <= level:
        #     res.append([])
        
        # res[level].append(root.val)

        # self.calc_lvl(root.left, res, level + 1)
        # self.calc_lvl(root.right, res, level + 1)
        