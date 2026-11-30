/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode partition(ListNode head, int x) {
        ListNode beforeDummy = new ListNode(-1);
        ListNode afterDummy = new ListNode(-1);

        ListNode before = beforeDummy;
        ListNode after = afterDummy;

        ListNode curr = head;
        while(curr!=null){
            if(curr.val<x){
                before.next = curr;
                before = before.next;
            }else{
                after.next = curr;
                after = after.next;
            }
            curr = curr.next;
        }
        before.next = afterDummy.next;
        after.next = null;

        return beforeDummy.next;

    }
}