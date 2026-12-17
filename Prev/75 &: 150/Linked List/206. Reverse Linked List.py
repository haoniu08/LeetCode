"""
Given the head of a singly linked list, reverse the list, and return the reversed list.

Example 1:
Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]

Example 2:
Input: head = [1,2]
Output: [2,1]

Example 3:
Input: head = []
Output: []
"""
class ListNode:
    def __init__(self, val, next):
        self.val = val
        self.next = next

class Solution:
    def reverseListIter(self, head: ListNode) -> ListNode:
        prev, curr = None, head

        while curr:
            # save curr.next, so curr can be later moved further
            temp = curr.next
            # curr.next, instead of pointing to curr.next, should be pointing to prev
            curr.next = prev
            # move prev first, because curr is still curr
            prev = curr
            # now it is safe to move curr, and curr.next is saves in temp already
            curr = temp
        
        return prev
    
    # if except the fist node
    def reverseListExceptFirst(self, head: ListNode) -> ListNode:
        if not head or not head.next:
            return head

        prev, curr = None, head.next

        while curr:
            # Save curr.next, so curr can be later moved further
            temp = curr.next
            # curr.next, instead of pointing to curr.next, should be pointing to prev
            curr.next = prev
            # Move prev first, because curr is still curr
            prev = curr
            # Now it is safe to move curr, and curr.next is saved in temp already
            curr = temp

        # Connect the first node to the new head of the reversed sublist
        head.next = prev

        return head
    
    def reverseListRecur(self, head: ListNode) -> ListNode:
        if not head:
            return None
        
        newHead = head

        if head.next:
            newHead = self.reverseListRecur(head.next)
            head.next.next = head
        
        head.next = None

        return newHead
    

    