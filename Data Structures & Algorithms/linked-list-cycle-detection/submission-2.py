# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # we want to detect if there is a loop in the linked list. One way we can do this would be to have an
        # array or set that tracks the value and if the value is already in the set then it must have seen itself
        # already suggesting a cycle. O(n) space complexity and O(n) time complexity

        # In order to get a space complexity of O(1) 

        while head and head.next != None:
            if head.val == -1001:
                return True
            head.val = -1001
            head = head.next
        return False

        # O(n) space complexity and O(n) time complexity