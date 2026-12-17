/**
 * Given the root of a binary search tree, and an integer k,
 * return the kth (1-indexed) smallest element in the tree.
 * 
 * Example 1:
 * Input: root = [3,1,4,null,2], k = 1
 * Output: 1
 * 
 * Example 2:
 * 
 * Input: root = [5,3,6,2,4,null,null,1], k = 3
 * Output: 3
*/

#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

struct TreeNode {
    int val;
    struct TreeNode *left;
    struct TreeNode *right;
} TreeNode;

// Solution 1: Inorder Traversal
void inorder(struct TreeNode* root, int k, int* counter, int* result) {
    if (root == NULL) {
        return;
    }
    inorder(root->left, k, counter, result);

    (*counter)++;
    if (*counter == k) {
        *result = root->val;
        return;
    }

    inorder(root->right, k, counter, result);
}

int kthSmallest(struct TreeNode* root, int k) {
    int counter = 0;
    int result = 0;
    inorder(root, k, &counter, &result);
    return result;
}

// Solution 2: Iterative Inorder Traversal
int kthSmallest(struct TreeNode* root, int k) {
    struct TreeNode* stack[1000];  // Assume the tree has at most 1000 nodes
    int top = -1;

    while (true) {
        while (root != NULL) {
            stack[++top] = root;
            root = root->left;
        }
        root = stack[top--];
        if (--k == 0) {
            return root->val;
        }
        root = root->right;
    }
}

// Solution 3: Morris Traversal
int kthSmallest(struct TreeNode* root, int k) {
    while (root != NULL) {
        if (root->left == NULL) {
            if (--k == 0) {
                return root->val;
            }
            root = root->right;
        } else {
            struct TreeNode* pre = root->left;
            while (pre->right != NULL && pre->right != root) {
                pre = pre->right;
            }
            if (pre->right == NULL) {
                pre->right = root;
                root = root->left;
            } else {
                pre->right = NULL;
                if (--k == 0) {
                    return root->val;
                }
                root = root->right;
            }
        }
    }
    return -1;
}

// Follow up: What if the BST is modified (insert/delete operations) often 
// and you need to find the kth smallest frequently?

// Solution 4: Augmented Tree Node
struct TreeNode {
    int val;
    int leftSize;
    struct TreeNode* left;
    struct TreeNode* right;
} TreeNode;


