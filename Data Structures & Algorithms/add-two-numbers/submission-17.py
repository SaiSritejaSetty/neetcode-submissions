# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy 
        carry = 0
        while l1 and l2:
            val1 = l1.val
            l1 = l1.next
            val2 = l2.val
            l2 = l2.next
            score = val1 + val2
            if carry>0:
                score += carry
            carry = 0
            if score >= 10:
                noncarry = score % 10
                carry = score // 10
                curr.next = ListNode(noncarry)
                curr = curr.next
            else:
                curr.next = ListNode(score)
                curr = curr.next
        while l1:
            val1 = l1.val + carry
            carry = val1 // 10
            val1 = val1 % 10
            curr.next = ListNode(val1)
            curr = curr.next
            l1 = l1.next
        while l2:
            val2 = l2.val + carry
            carry = val2 // 10
            val2 = val2 % 10
            curr.next = ListNode(val2)
            curr = curr.next
            l2 = l2.next
        if carry > 0:
            curr.next = ListNode(carry)
            curr = curr.next
        return dummy.next
