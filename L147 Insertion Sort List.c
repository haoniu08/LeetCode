/**
 * Given the head of a singly linked list, sort the list using insertion sort, 
 * and return the sorted list's head.
 * 
 * The steps of the insertion sort algorithm:
 * 1. Insertion sort iterates, consuming one input element each repetition and growing a sorted output list. 
 * 2. At each iteration, insertion sort removes one element from the input data, finds the location it belongs within the sorted list and inserts it there.
 * 3. It repeats until no input elements remain.
*/

/**
 * Constraints:
 * The number of nodes in the list is in the range [1, 5000].
 * -5000 <= Node.val <= 5000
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
struct ListNode* insertionSortList(struct ListNode* head) {
    // If the list is empty or has only one element, return the list
    if (!head || !head->next) {
        return head;
    }

    // Create a temporary node to store the sorted list
    struct ListNode* temp = (struct ListNode*)malloc(sizeof(struct ListNode));
    temp->next = head;
    struct ListNode* current = head->next;
    struct ListNode* prev = head;

    while (current) {
        if (prev->val <= current->val) {
            prev = current;
            current = current->next;
        } else {
            struct ListNode* prevTemp = temp;
            struct ListNode* currentTemp = temp->next;

            while (current->val > currentTemp->val) {
                prevTemp = currentTemp;
                currentTemp = currentTemp->next;
            }

            prev->next = current->next;
            current->next = currentTemp;
            prevTemp->next = current;
            current = prev->next;
        }
    }

    struct ListNode* newHead = temp->next;
    free(temp);
    return newHead;
}

// Solution 2
struct ListNode* insertSorted(struct ListNode* head, struct ListNode* nodeToInsert) {
    if (head == NULL || head->val >= nodeToInsert->val) {
        nodeToInsert->next = head;
        return nodeToInsert;
    }

    struct ListNode* current = head;
    while (current->next != NULL && current->next->val < nodeToInsert->val) {
        current = current->next;
    }

    nodeToInsert->next = current->next;
    current->next = nodeToInsert;
    return head;
}

// Function to perform insertion sort on the linked list
struct ListNode* insertionSortList(struct ListNode* head) {
    struct ListNode* sorted = NULL;
    struct ListNode* current = head;
    struct ListNode* next = NULL;

    while (current != NULL) {
        next = current->next; // Store the next item to be processed before rearranging

        // Insert current in sorted linked list
        sorted = insertSorted(sorted, current);

        // Move to next node
        current = next;
    }

    return sorted;
}
