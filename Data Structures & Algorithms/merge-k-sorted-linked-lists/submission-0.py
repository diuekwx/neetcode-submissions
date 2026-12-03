# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        
        for i in range(1, len(lists)):
            lists[i] = self.mergeLists(lists[i-1], lists[i])

        return lists[-1]
    
    def mergeLists(self, listOne, listTwo):
        dummy = ListNode()
        tail = dummy

        while listOne and listTwo:
            if listOne.val < listTwo.val:
                tail.next = listOne
                listOne = listOne.next
            else:
                tail.next = listTwo
                listTwo = listTwo.next
            tail = tail.next
        
        if listOne:
            tail.next = listOne
        if listTwo:
            tail.next = listTwo
        
        return dummy.next