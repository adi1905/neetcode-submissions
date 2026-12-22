# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque()
        ans = []
        if not root:
            return ans
        q.append(root)
        while q:
            level = len(q)
            #calculate the current level right view
            right_node = q[-1]
            ans.append(right_node.val)
            for i in range(level):
                #build the q for next level
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return ans