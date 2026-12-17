# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()
        cur = head
        while cur:
            if cur in seen:      # 這個節點走過了 → 繞回來了
                return True
            seen.add(cur)
            cur = cur.next
        return False             # 走到 None,沒有環