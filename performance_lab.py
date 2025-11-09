# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    # Your code here
    if not numbers:
        return None
    
    frequency = {}
    max_count = 0
    most_frequent_num = numbers[0]
    
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
        if frequency[num] > max_count:
            max_count = frequency[num]
            most_frequent_num = num
    
    return most_frequent_num

# Test cases for our first problem are found right here
print("Problem 1 Tests:")
print(most_frequent([1, 3, 2, 3, 4, 1, 3]))  # Expected: 3
print(most_frequent([1, 1, 2, 2]))           # Expected: 1 or 2 (tie)
print(most_frequent([5]))                    # Expected: 5
print(most_frequent([]))                     # Expected: None
"""
Time and Space Analysis for problem 1:
- Best-case: o(n) because we'll need to check every element at least once.
- Worst-case: O(n) Linear, so checking all the numbers in the list (time consuming)
- Average-case: O(n) needed to count all elements
- Space complexity: O(k) using k here to say unique elements (to basically store each unique number one time)
- Why this approach? hash map provides o(1) lookups 
- Could it be optimized? I would say that for a very large dataset that has small value range we could use array instead of hash map, but otherwise it could be optimized
"""


# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    # Your code here 
    seen = set()
    result = []
    
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    
    return result

print("\nProblem 2 Tests:")
print(remove_duplicates([4, 5, 4, 6, 5, 7]))  # Expected: [4, 5, 6, 7]
print(remove_duplicates([1, 1, 1, 1]))        # Expected: [1]
print(remove_duplicates([1, 2, 3]))           # Expected: [1, 2, 3]
print(remove_duplicates([]))                  # Expected: []

"""
Time and Space Analysis for problem 2:
- Best-case: o(n) - look at every entry once
- Worst-case: always process all the numbers
- Average-case: consistent performance for different inputs
- Space complexity: store the results and use memory for checking if any duplicates
- Why this approach? to preserve the order, maybe
- Could it be optimized? probably, but it is simple and it works.
"""

# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

def find_pairs(nums, target):
    # Your code here
    seen = set()
    pairs = set()
    
    for num in nums:
        complement = target - num
        if complement in seen:
            # Store pairs in sorted order to ensure uniqueness
            pair = tuple(sorted((num, complement)))
            pairs.add(pair)
        seen.add(num)
    
    return list(pairs)

print("\nProblem 3 Tests:")
print(find_pairs([1, 2, 3, 4], 5))    # Expected: [(1, 4), (2, 3)]
print(find_pairs([1, 2, 3, 4, 5], 6)) # Expected: [(1, 5), (2, 4)]
print(find_pairs([1, 2, 3], 7))       # Expected: []
print(find_pairs([], 5))              # Expected: []

"""
Time and Space Analysis for problem 3:
- Best-case: O(n) checking each number once
- Worst-case: processing all the numbers in the list
- Average-case: the performance is the same and consistent for any different inputs
- Space complexity: stores the numbers that have already been seen (space)
- Why this approach? because it could just remember seen numbers and then check for the pairs efficiently
- Could it be optimized? it can use less memory and run slower.
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n, initial_capacity=2):
    # Your code here 
    arr = [None] * initial_capacity
    capacity = initial_capacity
    size = 0
    
    print(f"Initial capacity: {capacity}")
    
    for i in range(n):
        if size == capacity:
            # time to resize
            new_capacity = capacity * 2
            print(f"Resizing from {capacity} to {new_capacity}")
            new_arr = [None] * new_capacity
            # copy our elements
            for j in range(capacity):
                new_arr[j] = arr[j]
            arr = new_arr
            capacity = new_capacity
        
        arr[size] = i  # add the new element
        size += 1
        print(f"Added element {i}, size: {size}/{capacity}")
    
    return arr[:size]  # returns only the filled portion

print("\nProblem 4 Tests:")
print("Adding 6 items:")
result = add_n_items(6)
print(f"Final result: {result}")

"""
Time and Space Analysis for problem 4:
- When do resizes happen? when the list is full, we make it bigger
- What is the worst-case for a single append? O(n) when we copy all of them
- What is the amortized time per append overall? O(1) average time is average
- Space complexity: O(n) the more the items the more the memory usage
- Why does doubling reduce the cost overall? copying happens less often. less work
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]
# Because: [1, 1+2, 1+2+3, 1+2+3+4]

def running_total(nums):
    # Your code here
    if not nums:
        return []
    
    result = []
    current_sum = 0
    
    for num in nums:
        current_sum += num
        result.append(current_sum)
    
    return result

print("\nProblem 5 Tests:")
print(running_total([1, 2, 3, 4]))  # Expected: [1, 3, 6, 10]
print(running_total([5]))           # Expected: [5]
print(running_total([]))            # Expected: []
print(running_total([2, 2, 2, 2])) # Expected: [2, 4, 6, 8]

"""
Time and Space Analysis for problem 5:
- Best-case:
- Worst-case:
- Average-case:
- Space complexity:
- Why this approach?
- Could it be optimized?

We could probably try to optimize the problem version here using two pointer approach

Optimized version using two pointers - trades O(n log n) time for O(1) space 
compared to the origina O(n) time, O(n) space solution

"""
def find_pairs_optimized(nums, target):
    nums_sorted = sorted(nums)
    left, right = 0, len(nums_sorted) - 1
    pairs = []
    
    while left < right:
        current_sum = nums_sorted[left] + nums_sorted[right]
        
        if current_sum == target:
            pairs.append((nums_sorted[left], nums_sorted[right]))
            left += 1
            right -= 1
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return pairs

print("\nOptimized Problem 3 Tests:")
print(find_pairs_optimized([1, 2, 3, 4], 5))    # Expected: [(1, 4), (2, 3)]
print(find_pairs_optimized([1, 2, 3, 4, 5], 6)) # Expected: [(1, 5), (2, 4)]

"""
Optimization Analysis for Problem 3:
Original way: Fast O(n) time, uses more memory O(n)
New way: Slower O(n log n) time, uses less memory O(1)

Trade-off: We choose between fast time or less memory. 
If we care about speed, we're gonna use the first way.
If we care about memory, use second way.
"""