class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # we want to find the longest substring without duplicate characters. ideally it would be done in one pass
        # duplicate characters i'm assuming means in xyz if we touch x or y or z then that counts as a duplicate
        # in that case we can do a sliding window with two pointers. alternatively we could append characters in an
        # array and check if the characters are already in the array

        # combining two pointer and an array is not a bad idea but checking if the element exists in the list is on
        # average O(n). we can use a similar approach then by using a set which is O(1) lookup on average because
        # internally the set is a hashmap
        longest = 0
        check = set()

        finger = 0
        finger2 = 0

        while finger2 < len(s):
            if s[finger2] in check:
                if len(check) > longest:
                    longest = len(check)
                
                check.remove(s[finger])
                finger += 1
            else:
                check.add(s[finger2])
                finger2 += 1

        if len(check) > longest:
            longest = len(check)
        return longest