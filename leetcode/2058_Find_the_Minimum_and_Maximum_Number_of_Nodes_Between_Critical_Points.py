from typing import Optional


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next_=None):
        self.val = val
        self.next = next_

class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> list[int]:
        ans = [-1, -1]
        pre = None
        node = head
        critical_points = []
        i = 0
        while node.next is not None:
            if pre is not None:
                if (pre > node.val and node.next.val > node.val) or (pre < node.val and node.next.val < node.val):
                    if len(critical_points) != 0:
                        if ans[0] == -1:
                            ans[0] = i - critical_points[-1]
                        else:
                            ans[0] = min(ans[0], i - critical_points[-1])
                    critical_points.append(i)
            i += 1
            pre = node.val
            node = node.next

        if len(critical_points) < 2:
            return ans
        ans[1] = critical_points[-1] - critical_points[0]
        return ans