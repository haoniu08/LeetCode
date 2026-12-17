/**
 * You are given an array of k linked-lists lists, each linked-list is sorted in ascending order.
 * Merge all the linked-lists into one sorted linked-list and return it.
 * 
 * Example 1:
 * Input: lists = [[1,4,5],[1,3,4],[2,6]]
 * Output: [1,1,2,3,4,4,5,6]
 * Explanation: The linked-lists are:
 * [
 *   1->4->5,
 *   1->3->4,
 *   2->6
 * ]
 * merging them into one sorted list:
 * 1->1->2->3->4->4->5->6
 * 
 * 
 * Example 2:
 * Input: lists = []
 * Output: []
 * 
 * 
 * Example 3:
 * Input: lists = [[]]
 * Output: []
 * 
 * Constraints:
 * k == lists.length
 * 0 <= k <= 104
 * 0 <= lists[i].length <= 500
 * -104 <= lists[i][j] <= 104
 * lists[i] is sorted in ascending order.
 * The sum of lists[i].length will not exceed 104.
*/

#include <stdio.h>
#include <stdlib.h>

typedef struct ListNode {
    int val;
    struct ListNode *next;
} ListNode;

// Solution 1: Sequential merge - brute force
struct ListNode* mergeTwoLists(struct ListNode* l1, struct ListNode* l2) {
    struct ListNode temp;
    struct ListNode* current = &temp;

    while (l1 != NULL && l2 != NULL) {
        if (l1->val < l2->val) {
            current->next = l1;
            l1 = l1->next;
        } else {
            current->next = l2;
            l2 = l2->next;
        }
        current = current->next;
    }

    if (l1 != NULL) {
        current->next = l1;
    } else {
        current->next = l2;
    }

    return temp.next;
}

struct ListNode* mergeKLists(struct ListNode** lists, int listsSize) {
    if (listsSize == 0) {
        return NULL;
    }

    struct ListNode* result = lists[0];
    for (int i = 1; i < listsSize; i++) {
        result = mergeTwoLists(result, lists[i]);
    }

    return result;
}

// Solution 2: Priority Queue
struct HeapNode {
    int val;
    struct ListNode *node;
};

void swap(struct HeapNode **x, struct HeapNode **y) {
    struct HeapNode* temp = *x;
    *x = *y;
    *y = temp;
}

void heapify(struct HeapNode **heap, int i, int size) {
    int smallest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < size && heap[left]->val < heap[smallest]->val) {
        smallest = left;
    }
    if (right < size && heap[right]->val < heap[smallest]->val) {
        smallest = right;
    }
    if (smallest != i) {
        swap(&heap[i], &heap[smallest]);
        heapify(heap, smallest, size);
    }
}

struct ListNode* mergeKLists(struct ListNode** lists, int listsSize) {
    if (listsSize == 0) return NULL;

    // Initialize a min heap
    struct HeapNode** heap = (struct HeapNode**)malloc(listsSize * sizeof(struct HeapNode*));
    int heapSize = 0;
    for (int i = 0; i < listsSize; i++) {
        if (lists[i] != NULL) {
            struct HeapNode* hNode = (struct HeapNode*)malloc(sizeof(struct HeapNode));
            hNode->val = lists[i]->val;
            hNode->node = lists[i];
            heap[heapSize++] = hNode;
        }
    }

    // Build the heap
    for (int i = (heapSize - 1) / 2; i >= 0; i--) {
        heapify(heap, i, heapSize);
    }

    struct ListNode* head = NULL, *tail = NULL;

    // Process the heap
    while (heapSize > 0) {
        struct HeapNode* root = heap[0];
        if (!head) {
            head = tail = root->node;
        } else {
            tail->next = root->node;
            tail = tail->next;
        }

        // Move to the next node of the extracted list
        if (root->node->next) {
            root->node = root->node->next;
            root->val = root->node->val;
        } else {
            // Replace root with last element and reduce heap size
            heap[0] = heap[heapSize - 1];
            heapSize--;
        }

        // Heapify the root again
        heapify(heap, 0, heapSize);
    }

    free(heap);
    return head;
}


