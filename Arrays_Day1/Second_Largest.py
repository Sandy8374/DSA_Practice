from typing import List


def second_largest(nums: List[int]) -> int:
    # TODO: Write your O(n) single-pass solution here
    if len(nums) < 2:
        return -1
    largest = nums[0]
    s_largest = float('-inf')
    for i in nums:
        if i > largest:
            s_largest = largest
            largest = i
        elif i > s_largest and i != largest:
            s_largest = i 
    if s_largest == float('-inf'):
        return -1
    else:
        return s_largest



# --- Test Runner ---
if __name__ == "__main__":
    test_cases = [
        ([12, 35, 1, 10, 34, 1], 34),
        ([10, 10, 5], 5),
        ([7, 7, 7, 7], -1),
        ([-10, -40, -25, -5], -10),
        ([42], -1),
        ([3, 9], 3),
        ([0, -1, 0], -1),
        ([100, 99, 98, 97], 99),
    ]

    for i, (nums, expected) in enumerate(test_cases, 1):
        result = second_largest(nums)
        status = "PASS" if result == expected else f"FAIL (got {result}, expected {expected})"
        print(f"Test {i}: {status}")