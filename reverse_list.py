# reverse_list.py

# ==========================================
# PART 1: Python Built-in Methods
# ==========================================

def reverse_with_slicing(lst):
    # Method 1: Slicing (Creates a new list)
    return lst[::-1]

def reverse_with_function(lst):
    # Method 2: reversed() built-in function (Creates an iterator)
    return list(reversed(lst))

def reverse_with_method(lst):
    # Method 3: .reverse() method (Modifies in-place)
    lst.reverse()
    # It returns None, so we don't return it here, the list is modified in place

# ==========================================
# PART 2: Manual Algorithmic Methods (Interview-Friendly)
# ==========================================

def reverse_two_pointers(lst):
    # Method 4: Two Pointers (In-place) - Best for interviews
    # Time Complexity: O(n), Space Complexity: O(1)
    left = 0
    right = len(lst) - 1
    
    while left < right:
        # Swap the elements
        lst[left], lst[right] = lst[right], lst[left]
        left += 1
        right -= 1
    return lst


def reverse_with_loop(lst):
    # Method 5: Iterating and building a new list
    # Time Complexity: O(n), Space Complexity: O(n)
    new_list = []
    # Loop from the end of the list to the beginning
    for i in range(len(lst) - 1, -1, -1):
        new_list.append(lst[i])
    return new_list


def reverse_recursive(lst):
    # Method 6: Recursion
    # Time Complexity: O(n^2) due to slicing, Space: O(n) for call stack
    if len(lst) == 0:
        return []
    return [lst[-1]] + reverse_recursive(lst[:-1])


# ==========================================
# DRIVER CODE TO TEST EVERYTHING
# ==========================================

def run_all_methods():
    print("=== PART 1: Python Built-in Methods ===\n")
    
    arr = [1, 2, 3, 4, 5]
    print(f"Original list for slicing/functions: {arr}\n")
    
    print(f"1. Slicing [::-1] -> {reverse_with_slicing(arr)}")
    print(f"2. reversed() function -> {reverse_with_function(arr)}")
    
    arr_copy = arr.copy()
    reverse_with_method(arr_copy)
    print(f"3. .reverse() method (In-place) -> {arr_copy}\n")

    print("\n=== PART 2: Interview Methods (Algorithms) ===\n")

    # Test Two Pointers
    arr1 = [1, 2, 3, 4, 5, 6]
    print("4. Two Pointers (In-Place)")
    print(f"   Original: {arr1}")
    reverse_two_pointers(arr1)
    print(f"   Result:   {arr1}\n")

    # Test Loop Iteration
    arr2 = ['A', 'B', 'C', 'D']
    print("5. For Loop Iteration (Out-of-Place)")
    print(f"   Original: {arr2}")
    res2 = reverse_with_loop(arr2)
    print(f"   Result:   {res2} (Original remains: {arr2})\n")

    # Test Recursion
    arr3 = [10, 20, 30, 40]
    print("6. Recursion (Out-of-Place)")
    print(f"   Original: {arr3}")
    res3 = reverse_recursive(arr3)
    print(f"   Result:   {res3} (Original remains: {arr3})\n")


if __name__ == "__main__":
    run_all_methods()
