"""
Dec-18-2026
1961. Check If String Is a Prefix of Array

Given a string s and an array of strings words, determine whether s is a prefix string of words.
A string s is a prefix string of words if s can be made by concatenating the first k strings in words 
for some positive k no larger than words.length.
Return true if s is a prefix string of words, or false otherwise.

Example 1:
Input: s = "iloveleetcode", words = ["i","love","leetcode","apples"]
Output: true
Explanation:
s can be made by concatenating "i", "love", and "leetcode" together.

Example 2:
Input: s = "iloveleetcode", words = ["apples","i","love","leetcode"]
Output: false
Explanation:
It is impossible to make s using a prefix of arr.

Constraints:
1 <= words.length <= 100
1 <= words[i].length <= 20
1 <= s.length <= 1000
words[i] and s consist of only lowercase English letters.
"""


"""
find length of the current word, compare s[start : start + length] equal to the current word
if not, return False
return True at end
Time    O(N)
SPACE   O(1)
"""

def is_prefix_string_1st(s: str, words: list[str]):
    start_idx = 0
    for word in words:
        # length = len(word)
        
        for idx, ch in enumerate(word):
            # if s[start_idx] != ch:
            if ch != s[start_idx]:
                return False
            start_idx += 1
            if start_idx == len(s) - 1:
                return True
    return True


s1 = "iloveleetcode"
words1 = ["i","love","leetcode","apples"]
output1 = True

s2 = "iloveleetcode"
words2 = ["apples","i","love","leetcode"]
output2 = False

        
assert is_prefix_string(s1, words1) == output1
assert is_prefix_string(s2, words2) == output2

strings = [s1, s2]
word_list = [words1, words2]
outputs = [output1, output2]

for string, words, output in zip(strings, word_list, outputs):
    res = is_prefix_string_1st(string, words) 
    assert res == output
    print(f'Assertion Error: expected: {output}, output: {res}')




def is_prefix_string_fix(s: str, words: list[str]):
    s_idx = 0
    for word in words:
        for idx, ch in enumerate(word):
            if ch != s[s_idx]:
                return False
            s_idx += 1
            if s_idx == len(s):
                return idx == len(word) - 1
                # if idx != len(word) - 1:
                #     return False 
                # else:    
                #     return True
    return False
    # return s_idx >= len(s)
    # return True