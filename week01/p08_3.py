"""

Given a string s, find the length of the longest substring without duplicate characters.



Example 1:

Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
Example 2:

Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
Example 3:

Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.


Constraints:

0 <= s.length <= 5 * 104
s consists of English letters, digits, symbols and spaces.

"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_map = {}  # char -> last_seen_index
        left = 0
        max_length = 0

        for right in range(len(s)):
            # If char is a duplicate within the current window
            if s[right] in char_map and char_map[s[right]] >= left:
                # Move left to the right of the previous occurrence
                left = char_map[s[right]] + 1

            # Update the last seen index of the character
            char_map[s[right]] = right
            # Calculate window size and update max
            max_length = max(max_length, right - left + 1)

        return max_length

str1 = "abcabcbb"
str2 = "bbbbb"
str3 = "pwwkew"

sol = Solution()
print(sol.lengthOfLongestSubstring(str1))
print(sol.lengthOfLongestSubstring(str2))
print(sol.lengthOfLongestSubstring(str3))