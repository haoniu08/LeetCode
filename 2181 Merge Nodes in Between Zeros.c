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
    if (head == NULL) return NULL;

    struct ListNode temp; // temp node to avoid special case handling for the head of the result list
    struct ListNode* tail = &temp; // This will be used to add new nodes
    tail->next = NULL;
    
    struct ListNode* start = head->next; // 'start' points to the first node after the initial zero
    struct ListNode* end = start; // 'end' will be used to sum values until the next zero

    int sum = 0; // To accumulate values between zeros
    while (end != NULL) {
        if (end->val != 0) {
            // Sum the values between zeros
            sum += end->val;
        } else if (sum > 0) {
            // When a zero is encountered and there is a non-zero sum, create a new node with this sum
            struct ListNode* newNode = (struct ListNode*)malloc(sizeof(struct ListNode));
            newNode->val = sum;
            newNode->next = NULL;
            tail->next = newNode; // Link the new node to the list
            tail = newNode; // Move the tail to the new node
            sum = 0; // Reset sum for the next segment
        }
        end = end->next; // Move the 'end' pointer to the next node
    }

    return temp.next; // Return the head of the newly formed list
}