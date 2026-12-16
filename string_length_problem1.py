# Given a string s, find the length of the longest substring without duplicate characters.

 

# Example 1:

# Input: s = "abcabcbb"
# Output: 3
# Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
# Example 2:

# Input: s = "bbbbb"
# Output: 1
# Explanation: The answer is "b", with the length of 1.
# Example 3:

# Input: s = "pwwkew"
# Output: 3
# Explanation: The answer is "wke", with the length of 3.
# Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
 

# Constraints:

# 0 <= s.length <= 105
# s consists of English letters, digits, symbols and spaces.


def lengthOfLongestSubstring(s):
        """
        :type s: str
        :rtype: int
        """
        substring = ""
        longest = 0

        for ch in s:
            if ch in substring:
                substring = substring[substring.index(ch) + 1:]
            substring += ch
            longest = max(longest, len(substring))

        return longest

a1 = lengthOfLongestSubstring("abccab")
print(a1)
