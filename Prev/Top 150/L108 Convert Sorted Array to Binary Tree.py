"""
This program converts a sorted array to a
hight-balanced binary tree.
"""

from typing import List

class TreeNode:
    def __init__(self, value=0, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> TreeNode:
        if not nums:
            return None
        
        mid = len(nums) // 2

        root = TreeNode(nums[0])
        root.left = self.sortedArrayToBST(nums[:mid])
        root.right = self.sortedArrayToBST(nums[mid+1:])

        return root
    
    # def sortedArrayToBST2(self, nums: List[int]) -> TreeNode:
    #     if not nums: 
    #         return None
        
    #     return self.treeHelper(nums)
    
    # def treeHelper(self, nums: List[int]) -> TreeNode:
        
    #     mid = len(nums) // 2

    #     root = TreeNode(nums[0])
    #     root.left = self.treeHelper(nums[:mid])
    #     root.right = self.treeHelper(nums[mid+1:])

    #     return TreeNode

def main():
    # Test case
    testArray = [-10,-3,0,5,9]
    solution1 = Solution()
    root = solution1.sortedArrayToBST(testArray)
    # print(root)

if __name__ == "__main__":
    main()

        