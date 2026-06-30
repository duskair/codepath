## v1 problem 1 prime number -------------------------------------------------------------------------------------------------------------
'''
1. Understand (inputs, outputs, edge cases, logic, ***tradeoffs/runtime/time complexity***)
inputs: positive integer
output: bool
edge cases: empty input, negative numbers
logic: check if number is divisible by divisors


n=5
1 x 5

n=9
1 x 9
3 x 3

36
1 x 36
2 x 18
3 x 12
4 x 9
6 x 6
n**0.5
36^0.5
2. Plan
    1. negative number
    2. i starts at 2


3. Implement
'''
def is_prime(n):
    if n <= 1:
        return False
    i = 2
    while i < n ** 0.5:
        if n % i == 0:
            return False
        i += 1
    return True    

# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True

print(is_prime(17))
print(is_prime(36))

## v1 problem 2 two-pointer reverse list ------------------------------------------------------------------------------------------------
'''
1. Understand (inputs, outputs, edge cases, logic, ***tradeoffs/runtime/time complexity***)
inputs: list of integers
output: list of integers in reverse order
edge cases: empty list
logic: use two pointers to swap until middle

2. Plan
    1. initialize the pointers
    2. while loop, stop when pointers equal
    3. swap elements at pointer position
    4. increment pointers
    5. return list

3. Implement
'''

def reverse_list(lst):
    left = 0
    right = len(lst) - 1
    while left < right:
        lst[left], lst[right] = lst[right], lst[left]
        left += 1
        right -= 1
    return lst

print(reverse_list([1, 2, 3, 4, 5]))

## v1 problem 3 reverse list slicing ---------------------------------------------------------------------------------------------------
'''
1. Understand (inputs, outputs, edge cases, logic, ***tradeoffs/runtime/time complexity***)
inputs: list of integers
output: list of integers in reverse order
edge cases: empty list
logic: slicing

2. Plan
    1. slicing

3. Implement

Which has better time complexity? none both O(n)
Which has better space complexity? two pointer
'''
## v1 problem 4 move even integers -----------------------------------------------------------------------------------------------------
'''
1. Understand (inputs, outputs, edge cases, logic, ***tradeoffs/runtime/time complexity***)
inputs: integer list nums
output: list with even integers moved to the beginning
edge cases: empty list, data types
logic: two pointer

2. Plan
    1. initialize pointers
    2. while loop, stop when pointers equal
    3. if left is even, increment left
    4. if right is odd, decrement right
    5. else swap left and right

3. Implement
'''
def sort_list_by_parity(nums):
    left = 0
    right = len(nums) - 1
    while left < right:
        if nums[left] % 2 == 0: # check if even
            left += 1
        elif nums[right] % 2 != 0: # check if odd
            right -= 1
        else:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
        return nums
    