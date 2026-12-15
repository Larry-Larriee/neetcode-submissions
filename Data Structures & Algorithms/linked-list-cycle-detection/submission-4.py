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

        # In order to get a space complexity of O(1) we can use the tortoise and hare method where there are two 
        # pointers but one goes twice as fast meaning if there's a cycle eventually they will collide likely around
        # n. Imagine the tortoise increases by one and the hare is closing the gap by increasing by two. If the tortoise
        # takes 10 moves to move 10 feet the hare takes 10 moves to move 20 feet so it finishes in half the time. That's
        # why it's O(n) 

        tortoise = head
        hare = head

        while hare and hare.next is not None:
            if hare.next.next == tortoise.next:
                return True
            hare = hare.next.next
            tortoise = tortoise.next

        return False