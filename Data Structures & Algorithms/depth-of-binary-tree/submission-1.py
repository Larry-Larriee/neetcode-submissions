# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        max_depth = self.maxHelper(root, 0)
        return max_depth


    def maxHelper(self, root, count):
        if(root == None):
            return count

        count+=1
        return max(self.maxHelper(root.left, count), self.maxHelper(root.right, count))
        
        