"""
Given the roots of two binary trees root and subRoot, return true if there is a subtree of root with the same structure and node values of subRoot and false otherwise.
A subtree of a binary tree tree is a tree that consists of a node in tree and all of this node's descendants. The tree tree could also be considered as a subtree of itself.

Example 1:
Input: root = [3,4,5,1,2], subRoot = [4,1,2]
Output: true

Example 2:
Input: root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2]
Output: false
"""
class TreeNode:
    def __init__(self, val, left, right):
        self.val = val
        self.right = right
        self.left = left
    
class Solution:
    def isSubtree(self, p, q) -> bool:
        if not q:
            return True
        if not p:
            return False
        
        if self.isSameTree(p, q):
            return True
        
        return self.isSubtree(p.left, q) or self.isSubtree(p.right, q)


    def isSameTree(self, p, q) -> bool:
        if not q and not p:
            return True
        
        if p and q and p.val == q.val:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

        return False
        