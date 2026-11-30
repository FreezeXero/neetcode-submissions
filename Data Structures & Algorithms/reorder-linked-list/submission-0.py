# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        nodeList = [] # We initialize our node list. 
        curr = head

        while curr: # loops through the LinkList and appending every node to our node list  
            nodeList.append(curr)
            curr = curr.next
        
        # Initialize two-pointer method: left and right pointers
        left = 0
        right = len(nodeList) - 1

        while left < right: # Our stopping condition 
            nodeList[left].next = nodeList[right]
            nodeList[right].next = nodeList[left + 1] 

            left += 1
            right -= 1
        
        nodeList[left].next = None

        

        