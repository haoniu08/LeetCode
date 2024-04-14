/**
 * Given the head of a sorted linked list, delete all nodes that have duplicate numbers, 
 * leaving only distinct numbers from the original list. Return the linked list sorted as well.
*/
#include <stdio.h>
#include <stdlib.h>

/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */

struct ListNode {
    int val;
    struct ListNode *next;
} ListNode;

// Solution 1
struct ListNode* deleteDuplicates(struct ListNode* head) {
    if (!head || !head->next) {
        return head;
    }

    struct ListNode* temp = (struct ListNode*)malloc(sizeof(struct ListNode));
    temp->next = head;
    struct ListNode* prev = temp;
    struct ListNode* current = head;

    while (current) {
        while (current->next && current->val == current->next->val) {
            current = current->next;
        }

        if (prev->next == current) {
            prev = current;
        } else {
            prev->next = current->next;
        }

        current = current->next;
    }

    return temp->next;
}

// Solution 2
struct ListNode* deleteDuplicates(struct ListNode* head) {
    if (!head || !head->next) {
        return head;
    }

    // Create a sentinel node
    struct ListNode dummy;
    dummy.val = 0;
    dummy.next = head;

    // Predecessor is the last node before the sublist of duplicates
    struct ListNode* pred = &dummy;

    while (head != NULL) {
        // If it's a beginning of duplicates sublist
        // skip all duplicates
        if (head->next != NULL && head->val == head->next->val) {
            // Move to the end of duplicates sublist
            while (head->next != NULL && head->val == head->next->val) {
                head = head->next;
            }
            // Skip all duplicates
            pred->next = head->next;
        } else {
            // Otherwise, move predecessor
            pred = pred->next;
        }

        // Move forward
        head = head->next;
    }
    
    return dummy.next;
}