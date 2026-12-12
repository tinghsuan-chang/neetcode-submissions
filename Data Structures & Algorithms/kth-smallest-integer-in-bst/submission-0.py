# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        ascending = []
        
        def dfs(current_node):
            if current_node and len(ascending) < k:
                dfs(current_node.left)
                if len(ascending) < k:
                    ascending.append(current_node.val)
                else:
                    return
                dfs(current_node.right)
        
        dfs(root)
        return ascending[-1]
    
# Time: O(h+k), h: height of BST, reaching the smallest node requires O(h)
# Space: O(h+k), ascending list O(k), recursion stack O(h)
        