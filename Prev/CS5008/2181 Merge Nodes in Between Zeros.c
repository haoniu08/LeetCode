/**
 * You are given the head of a linked list, which contains a series of integers separated by 0's.
 * The beginning and end of the linked list will have Node.val == 0.
 * For every two consecutive 0's, merge all the nodes lying in between them into a single node, 
 * whose value is the sum of all the merged nodes. The modified list should not contain any 0's.
 * Return the head of the modified linked list.
 * 
 * Example 1:
 * 
 * Input: head = [0, 3, 1, 0, 4, 5, 2, 0]
 * Output: [4,11]
 * Explanation: 
 * The above figure represents the given linked list. The modified list contains
 * - The sum of the nodes marked in green: 3 + 1 = 4.
 * - The sum of the nodes marked in red: 4 + 5 + 2 = 11.
 * 
 * Example 2:
 * 
 * Input: head = [0,1,0,3,0,2,2,0]
 * Output: [1,3,4]
 * Explanation: 
 * The above figure represents the given linked list. The modified list contains
 * - The sum of the nodes marked in green: 1 = 1.
 * - The sum of the nodes marked in red: 3 = 3.
 * - The sum of the nodes marked in yellow: 2 + 2 = 4.
*/

#include <stdio.h>
#include <stdlib.h>

typedef struct ListNode {
    int val;
    struct ListNode *next;
} ListNode;

// Solution 1
struct ListNode* mergeNodes(struct ListNode* head) {

    if (head == NULL) {
        return NULL;
    }

    struct ListNode temp;
    struct ListNode* current = &temp;
    int sum = 0;

    while (head != NULL) {
        if (head->val != 0) {
            sum += head->val;
        } else {
            if (sum != 0) {
                struct ListNode* newNode = (struct ListNode*)malloc(sizeof(struct ListNode));
                newNode->val = sum;
                newNode->next = NULL;
                current->next = newNode;
                current = newNode;
                sum = 0;
            }
        }
        head = head->next;
    }

    return temp.next;    
}

// Solution 2: Two pointers
struct ListNode* mergeNodes(struct ListNode* head) {
    // Creating a temp node that helps in manipulating the head easily.
    struct ListNode* temp = (struct ListNode*) malloc(sizeof(struct ListNode));
    temp->next = head;
    
    // Pointers for traversal and building the new list.
    struct ListNode* prev = temp;
    struct ListNode* curr = head->next;  // Start from the first node after the initial zero.
    
    int sum = 0;  // To accumulate values between zeros.
    while (curr != NULL) {
        if (curr->val == 0) {
            // We've reached the end of a segment.
            prev->next = (struct ListNode*) malloc(sizeof(struct ListNode));  // Create a new node.
            prev->next->val = sum;  // Assign the sum to this node.
            prev = prev->next;  // Move the 'prev' pointer to this new node.
            sum = 0;  // Reset sum for the next segment.
        } else {
            // Accumulate values in 'sum'.
            sum += curr->val;
        }
        curr = curr->next;  // Move to the next node.
    }
    
    // Close the last node.
    prev->next = NULL;
    
    // The original head node was a temp 0 and needs to be freed to avoid memory leaks.
    struct ListNode* result = temp->next;
    
    return result;  // Return the new modified list, starting from the first real node.
}

// Solution 3: Two pointers
struct ListNode* mergeNodes(struct ListNode* head) {
    struct ListNode* prev = head, *curr = head->next;
 
    while (curr && curr->next) {
        if (curr->next->val != 0) {
            curr->next->val += curr->val;
            curr = curr->next;
        } else {
            prev->next = curr;
            prev = curr;
            curr = curr->next;
        }
    }
    prev->next = NULL;
    return head->next;
}