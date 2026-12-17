"""
Given the root of a binary search tree, and an integer k, return the kth smallest value 
(1-indexed) of all the values of the nodes in the tree.

Example 1:
Input: root = [3,1,4,null,2], k = 1
Output: 1

Example 2:
Input: root = [5,3,6,2,4,null,null,1], k = 3
Output: 3
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def kthSmallestDFSRecursive(self, root: TreeNode, k: int) -> int:
        # traverse: left, root, right?
        count = 0
        res = None
        
        def inOrderTraversal(node):
            if not node:
                return
            self.inOrderTraversal(node.left)
            count += 1
            if count == k:
                res = node.val
                return            
            self.inOrderTraversal(node.right)        
        inOrderTraversal(root)
        return res
    
    def kthSmallestDFSIterative(self, root: TreeNode, k: int) -> int:
        stack = []
        cur = root

        while stack or cur:
            while cur:
                stack.append(cur)
                cur = cur.left
            cur = stack.pop()
            k -= 1
            if k == 0:
                return cur.val
            cur = cur.right
    




