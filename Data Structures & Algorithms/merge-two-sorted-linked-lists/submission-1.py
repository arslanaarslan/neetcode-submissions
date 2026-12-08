# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        merge_list = None
        merge_list_curr = None
        list1_curr = list1
        list2_curr = list2
        list1_nxt = None
        list2_nxt = None
        while list1_curr or list2_curr:
            if list1_curr and list2_curr:
                if list1_curr.val <= list2_curr.val:
                    if merge_list == None:
                        merge_list = list1_curr
                        merge_list_curr = merge_list
                    list1_nxt = list1_curr.next
                    merge_list_curr.next = list1_curr
                    merge_list_curr = merge_list_curr.next
                    list1_curr = list1_nxt
                    merge_list_curr.next = None
                else:
                    if merge_list == None:
                        merge_list = list2_curr
                        merge_list_curr = merge_list
                    list2_nxt = list2_curr.next
                    merge_list_curr.next = list2_curr
                    merge_list_curr = merge_list_curr.next
                    list2_curr = list2_nxt
                    merge_list_curr.next = None
            else:
                if list1_curr:
                    if merge_list == None:
                        merge_list = list1_curr
                        merge_list_curr = merge_list
                    list1_nxt = list1_curr.next
                    merge_list_curr.next = list1_curr
                    merge_list_curr = merge_list_curr.next
                    list1_curr = list1_nxt
                    merge_list_curr.next = None
                else:
                    if merge_list == None:
                        merge_list = list2_curr
                        merge_list_curr = merge_list
                    list2_nxt = list2_curr.next
                    merge_list_curr.next = list2_curr
                    merge_list_curr = merge_list_curr.next
                    list2_curr = list2_nxt
                    merge_list_curr.next = None
                
        return merge_list


        