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
    // struct ListNode* head = head;

    while (head) {
        while (head->next && head->val == head->next->val) {
            head = head->next;
        }

        if (prev->next == head) {
            prev = head;
        } else {
            prev->next = head->next;
        }

        head = head->next;
    }

    return temp->next;
}

// Solution 2: Recursive
struct ListNode* deleteDuplicates(struct ListNode* head) {
    if (head == NULL || head->next == NULL) {
        return head;
    }
    
    if (head->val == head->next->val) {
        while (head->next != NULL && head->val == head->next->val) {
            head = head->next;
        }
        return deleteDuplicates(head->next);
    } else {
        head->next = deleteDuplicates(head->next);
    }
    
    return head;
}