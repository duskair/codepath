# v1 problem 1 -----------------------------------------------------------------------------------------------------
# from itertools import count


# class Node:
# 	def __init__(self, value, next=None):
# 		self.value = value
# 		self.next = next

# head = Node(4, Node(3, Node(2)))



#print(to_string(head))

# v1 problem 2 -----------------------------------------------------------------------------------------------------

# class Node:
# 	def __init__(self, value, next=None):
# 		self.value = value
# 		self.next = next

# def count_element(head, val):
# 	count = 0
# 	current = head
# 	while current:
# 		if current.value == val:
# 			count += 1
# 		current = current.next
# 	return count
    

# def to_string(head): # to test your list
#     parts, cur = [], head
#     while cur:
#         parts.append(str(cur.value))
#         cur = cur.next
#     return " -> ".join(parts) if parts else "EMPTY"

# head = Node(3, Node(1, Node(2, Node(1))))
# print(to_string(head))

# print(count_element(head, 1))
# v1 problem 3 -----------------------------------------------------------------------------------------------------

class Node:
    def __init__(self, value=None, next=None):
        self.value = value
        self.next = next
        
        
# Helper function to print the linked list
def print_list(node):
    current = node
    while current:
        print(current.value, end=" -> " if current.next else "")
        current = current.next
    print()


# I have a bug! 
def remove_tail(head):
    if head is None: # If the list is empty, return None
        return None
    if head.next is None: # If there's only one node, removing it leaves the list empty
        return None 
		
	# Start from the head and find the second-to-last node
    current = head
    while current.next.next: 
        current = current.next

    current.next = None # Remove the last node by setting second-to-last node to None
    return head.value

head = Node(1, Node(2, Node(3, Node(4))))
print(remove_tail(head))
print_list(head)
# v1 problem 4 -----------------------------------------------------------------------------------------------------

class Node:
   def __init__(self, value, next=None):
       self.value = value
       self.next = next

def find_middle_element(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

# v1 problem 5 -----------------------------------------------------------------------------------------------------
'''
Understand
    palindrome, return bool
    edge case: empty list, single node
Plan
    1. initialize slow and fast pointer, increment 1:2, middle of list
    2. reverse second half of list to compare with first half, return true if matches, false otherwise


'''

class Node:
   def __init__(self, value, next=None):
       self.value = value
       self.next = next

def is_palindrome(head):
    if head.next is None or head is None:
        return True

    slow = fast = head
    
    while fast and fast.next: # finds middle of list
        slow = slow.next
        fast = fast.next.next


    prev = None
    curr = slow
    while curr:
        temp = curr.next
        curr.next = prev
        prev = curr
        curr = temp

# ex: 1 2 3 4 5

# 1 2 3 2 1
# 1 2 3

    

# # reverses list
#     prev = None 
#     curr = head
#     while curr:
#         temp = curr.next
#         curr.next = prev
#         prev = curr
#         curr = temp
        
#     return prev
    

# v1 problem 6 -----------------------------------------------------------------------------------------------------