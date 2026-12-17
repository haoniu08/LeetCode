/**
 * Given the root of a binary tree, determine if it is a valid binary search tree (BST).
 * 
 * A valid BST is defined as follows:
 * 1. The left subtree of a node contains only nodes with keys less than the node's key.
 * 2. The right subtree of a node contains only nodes with keys greater than the node's key.
 * 3. Both the left and right subtrees must also be binary search trees.
 * 
 * Example 1:
 * Input: root = [2,1,3]
 * Output: true
 * 
 * Example 2:
 * Input: root = [5,1,4,null,null,3,6]
 * Output: false
 * Explanation: The root node's value is 5 but its right child's value is 4.
*/

#include <stdio.h>
#include <stdlib.h>
#include <limits.h>
#include <stdbool.h>

// Definition for a binary tree node.

struct TreeNode {
    int val;
    struct TreeNode *left;
    struct TreeNode *right;
}TreeNode;

/**
 * Wrong Answer
 * Because it only checks the left and right child of the root node, not the whole tree.
 * 
*/
bool isValidBST(struct TreeNode* root) {
    
    if (root == NULL) {
        return true;
    }

    if (root->left != NULL && root->left->val >= root->val) {
        return false;
    }

    if (root->right != NULL && root->right->val <= root->val) {
        return false;
    }

    return isValidBST(root->left) && isValidBST(root->right);
}

// Solution 1: Recursive Range Check
bool isValidBSTHelper(struct TreeNode* root, long min, long max) {
    if (root == NULL) {
        return true;
    }

    if (root->val <= min || root->val >= max) {
        return false;
    }

    return isValidBSTHelper(root->left, min, root->val) && isValidBSTHelper(root->right, root->val, max);
}

bool isValidBST(struct TreeNode* root) {
    return isValidBSTHelper(root, LONG_MIN, LONG_MAX);
}

// Solution 2: Inorder Traversal
bool inOrderTraversal(struct TreeNode* node, struct TreeNode** lastNode) {
    if (node == NULL) return true;
    
    // Traverse left subtree
    if (!inOrderTraversal(node->left, lastNode)) return false;
    
    // Check current node value with the last visited node value
    if (*lastNode != NULL && (*lastNode)->val >= node->val) return false;
    
    // Update last visited node
    *lastNode = node;

    // Traverse right subtree
    return inOrderTraversal(node->right, lastNode);
}

bool isValidBST(struct TreeNode* root) {
    struct TreeNode* lastNode = NULL;
    return inOrderTraversal(root, &lastNode);
}