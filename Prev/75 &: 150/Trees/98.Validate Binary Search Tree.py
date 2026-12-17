"""
Given the root of a binary tree, determine if it is a valid binary search tree (BST).
A valid BST is defined as follows:
The left 
subtree of a node contains only nodes with keys less than the node's key.
The right subtree of a node contains only nodes with keys greater than the node's key.
Both the left and right subtrees must also be binary search trees.
 
Example 1:
Input: root = [2,1,3]
Output: true

Example 2:
Input: root = [5,1,4,null,null,3,6]
Output: false
Explanation: The root node's value is 5 but its right child's value is 4.
"""
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isValidBSTDFS(self, root: TreeNode) -> bool:
        # valid if left < root < right
        def isValid(node, low=float("-inf"), high=float("inf")) -> bool:
            if not root:
                return True
            
            if not (low < node.val < high):
                return False

            return isValid(node.left, low, node.val) and isValid(node.right, node.val, high)
            
        # valid if true for left subtree
        # valid if true for right subtree

        return isValid(root)
    
    def isValidBSTBFS(self, root: TreeNode) -> bool:
        if not root:
            return True
        
        q = deque([(root, float('-inf'), float('inf'))])

        while q:
            node, left, right = q.popleft()

            if not (left < node.val < right):
                return False
            
            if node.left:
                q.append(node.left, left, node.val)
            
            if node.right:
                q.append(node.right, node.val, right)
        
        return True

                    