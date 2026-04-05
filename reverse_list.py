# reverse_list.py

def reverse_two_pointers(lst):
    # Method 1: Two Pointers (In-place) - Best for interviews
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
    # Method 2: Iterating and building a new list
    # Time Complexity: O(n), Space Complexity: O(n)
    new_list = []
    # Loop from the end of the list to the beginning
    for i in range(len(lst) - 1, -1, -1):
        new_list.append(lst[i])
    return new_list


def reverse_recursive(lst):
    # Method 3: Recursion
    # Time Complexity: O(n^2) due to slicing, Space: O(n) for call stack
    if len(lst) == 0:
        return []
    return [lst[-1]] + reverse_recursive(lst[:-1])


def run_interview_methods():
    print("--- Interview Solutions for Reversing a List ---\n")
    
    # Test Two Pointers
    arr1 = [1, 2, 3, 4, 5]
    print("Method 1: Two Pointers (In-Place)")
    print(f"Original: {arr1}")
    reverse_two_pointers(arr1)
    print(f"Result:   {arr1}\n")

    # Test Loop Iteration
    arr2 = ['A', 'B', 'C', 'D']
    print("Method 2: For Loop Iteration (Out-of-Place)")
    print(f"Original: {arr2}")
    res2 = reverse_with_loop(arr2)
    print(f"Result:   {res2} (Original remains: {arr2})\n")

    # Test Recursion
    arr3 = [10, 20, 30, 40]
    print("Method 3: Recursion (Out-of-Place)")
    print(f"Original: {arr3}")
    res3 = reverse_recursive(arr3)
    print(f"Result:   {res3} (Original remains: {arr3})\n")


if __name__ == "__main__":
    run_interview_methods()
