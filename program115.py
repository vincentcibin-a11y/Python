def reverse(head):
    prev=None
    curr=head

    while curr:
        nxt=curr.nxt
        curr.nxt=prev
        prev=curr
        curr=next
    return prev