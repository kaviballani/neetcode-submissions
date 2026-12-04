# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #given head, reverse list and return new beginning of the list
        if (not head or not head.next):
            return head
        else:
            prev = None
            while head:
                next = head.next #save the next item
                head.next = prev #set our next pointer to the preceding item
                prev = head #we are now the preceding item
                head = next  #new item at the next pointer        
        return prev
