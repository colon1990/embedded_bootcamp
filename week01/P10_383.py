"""
Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.



Example 1:

Input: ransomNote = "a", magazine = "b"
Output: false
Example 2:

Input: ransomNote = "aa", magazine = "ab"
Output: false
Example 3:

Input: ransomNote = "aa", magazine = "aab"
Output: true


Constraints:

1 <= ransomNote.length, magazine.length <= 105
ransomNote and magazine consist of lowercase English letters.
"""

from collections import Counter

class Solution(object):
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # Count characters in both
        note_counts = Counter(ransomNote)
        mag_counts = Counter(magazine)

        # Check if magazine has enough of each letter
        for char, count in note_counts.items():
            if mag_counts[char] < count:
                return False
        return True
