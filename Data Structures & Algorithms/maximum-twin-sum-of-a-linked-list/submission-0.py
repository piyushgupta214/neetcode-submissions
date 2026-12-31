# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        # Approach 1: loop through the linked list and store the value in an array and then use two pointers from start to end to get the twin sum 

        curr = head
        list = []
        while curr:
            list.append(curr.val)
            curr = curr.next
        n = len(list)
        maxSum = 0
        i = 0
        while i <= (n/2-1):
            currSum = list[i] + list[n-1-i]
            maxSum = max(currSum, maxSum)
            i += 1
        
        return maxSum
        
        