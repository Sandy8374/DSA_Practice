from typing import List


def rotate_array(nums: List[int], k: int) -> List[int]:
    """
    Problem: Rotate Array to the Right by K Steps
    --------------------------------------------
    Given an integer array `nums`, rotate the array to the right by `k` steps,
    where `k` is non-negative.

    Note:
    - Try to solve it in O(n) time and O(1) extra space (in-place) using
      the array reversal pattern, or return the modified list.
    - Watch out for when `k` is greater than the length of `nums`!

    Example 1:
    Input: nums = [1, 2, 3, 4, 5, 6, 7], k = 3
    Output: [5, 6, 7, 1, 2, 3, 4]
    Explanation:
    rotate 1 step to the right: [7, 1, 2, 3, 4, 5, 6]
    rotate 2 steps to the right: [6, 7, 1, 2, 3, 4, 5]
    rotate 3 steps to the right: [5, 6, 7, 1, 2, 3, 4]

    Example 2:
    Input: nums = [-1, -100, 3, 99], k = 2
    Output: [3, 99, -1, -100]
    """
    # TODO: Write your solution here
    n = len(nums)
    k = n % k
    
    
    


# ==========================================
# Test Cases (Run this file to test)
# ==========================================
def run_tests():
    test_cases = [
        # (nums, k, expected_output, description)
        ([1, 2, 3, 4, 5, 6, 7], 3, [5, 6, 7, 1, 2, 3, 4], "Standard rotation"),
        ([-1, -100, 3, 99], 2, [3, 99, -1, -100], "Negative numbers"),
        ([1, 2, 3], 4, [3, 1, 2], "k larger than array length (k > n)"),
        ([1, 2, 3, 4], 0, [1, 2, 3, 4], "Zero rotations (k = 0)"),
        ([1, 2, 3, 4], 4, [1, 2, 3, 4], "Full rotation (k == n)"),
        ([10], 5, [10], "Single element array"),
        ([], 3, [], "Empty array"),
    ]

    for i, (nums, k, expected, desc) in enumerate(test_cases, 1):
        # Passing a copy so original test input isn't mutated before printing
        result = rotate_array(nums.copy(), k)
        if result == expected:
            print(f"✅ Test {i} Passed: {desc}")
        else:
            print(f"❌ Test {i} Failed: {desc}")
            print(f"   Input:    nums={nums}, k={k}")
            print(f"   Expected: {expected}")
            print(f"   Got:      {result}\n")


if __name__ == "__main__":
    run_tests()