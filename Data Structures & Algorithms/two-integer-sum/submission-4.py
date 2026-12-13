class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # indexes can't add themselves. we want two sums in an array that they add up to the target
        # one approach we could try doing is adding up 2 pointers where one is at the start one is at
        # the end. another way is just iterating the array where we try every combination but that would
        # be O(n^2) but by using two pointers we could constantly be checking whether we should adjust the
        # left or the right side. this would make an O(n) approach since we only need to cycle the length
        # of the array once

        # hold on the array is it sorted. no so the finger approach won't work. 

        # we know the target and need two numbers. we could make a hashmap where the key is the current number
        # (back to iterating not two pointer) and the value is its index. Before doing that though we subtract
        # target from the current number to get the number we need to be the second number and if that's in 
        # the hashmap then we found our two sums. the takeaway here is we can use a hashmap to store canadites
        # and trade time complexity for space complexity of storing values

        table = {}

        for i in range(len(nums)):
            result = target - nums[i]
            
            if result in table:
                return [table[result], i]
            else:
                table[nums[i]] = i