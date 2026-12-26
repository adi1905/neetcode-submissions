# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        tree_str = ""
        def helper(node):
            nonlocal tree_str
            if not node:
                tree_str+="N,"
                return
            
            tree_str+=(str(node.val) + ",")
            helper(node.left)
            helper(node.right)
        helper(root)
        return tree_str
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        tree_list = iter(data.split(","))
        def helper2():
            val = next(tree_list)
            if val == "N":
                return None
            
            node = TreeNode(int(val))
            node.left = helper2()
            node.right = helper2()
            return node
        return helper2()

