class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def reverse(head):
    prev=None
    current=head

    while current:
        next=current.next
        current.next=prev
        prev=current
        current=next
    return prev