# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    """
    Input: root
    Output: a list that contains a list of the node values at a certain level from left to right

    Plan:
    - use bfs
        - queue will store nodes to be explored
        - while q
            - store q length to remember how many items in that level
            - loop through the q
                - pop the element from the queue and add it to level
                - add its children to the q
            - add level to list of levels
        - return level list


    """


    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []

        q = deque([root])


        """"
        q=[root], level=[], qlen=1

        """
        while q:
            qLen = len(q)

            level = []
            for i in range(qLen):
                node = q.popleft()
                if node:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if level:
                res.append(level)

        return res

        