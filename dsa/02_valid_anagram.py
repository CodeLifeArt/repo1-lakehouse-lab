# Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.

# Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order.


# Example 1:

# Input: s = "racecar", t = "carrace"

# Output: true

# Example 2:

# Input: s = "jar", t = "jam"

# Output: false

# Example 3:

# Input: s = "x", t = "x"

# Output: true

# Constraints:

# 1 <= s.length, t.length <= 5 * 10^4
# s and t consist of lowercase English letters.

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """Return True if the two strings are anagrams of each other."""
        # If the lengths differ, they cannot be anagrams.
        if len(s) != len(t):
            return False

        # Build a 26-item frequency count for the lowercase English letters.
        count = [0] * 26
        print(f"Initial count: {count}")
        for ch in s:
            count[ord(ch) - ord("a")] += 1
        print(f"Count after processing '{s}': {count}")
        for ch in t:
            count[ord(ch) - ord("a")] -= 1
            print(f"Count after processing '{ch}' from '{t}': {count}")
        print(f"Count after processing '{t}': {count}")

        # If all counts are zero, the strings are anagrams.
        return all(c == 0 for c in count)

s=Solution()
s.isAnagram("racecar", "carrace")