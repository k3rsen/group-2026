def find_duplicate(nums):
    n = len(nums) - 1
    if len(nums) < 2:
        raise ValueError("Список слишком короткий")
    for x in nums:
        if x < 1 or x > n:
            raise ValueError("Число вне допустимого диапазона")
    slow = nums[0]
    fast = nums[nums[0]]
    while slow != fast:
        slow = nums[slow]
        fast = nums[nums[fast]]
    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow