"""
Given two integer arrays preorder and inorder where preorder is the preorder traversal of a
binary tree and inorder is the inorder traversal of the same tree, construct and return the binary tree.

Example 1:
Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]

Example 2:
Input: preorder = [-1], inorder = [-1]
Output: [-1]
"""
from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, pre: List[int], ino: List[int]) -> Optional[TreeNode]:
        if not pre or not ino:
            return None
        
        root = TreeNode(pre[0])
        m = ino.index(pre[0])

        root.left = self.buildTree(pre[1 : m + 1], ino[:m])
        root.right = self.buildTree(pre[m + 1 :], ino[m + 1 :])

        return root
    
    def buildTree2(self, pre: List[int], ino: List[int]) -> Optional[TreeNode]:
        if not pre or not ino:
            return None
        
        root_val = pre.pop(0)
        root = TreeNode(root_val)

        # Find the index of the root in inorder
        root_index = ino.index(root_val)

        # Build the left and right subtrees
        root.left = self.buildTree(pre, ino[:root_index])
        root.right = self.buildTree(pre, ino[root_index + 1:])

        return root