"""
Given an array of strings strs, group the 
anagrams together. You can return the answer in any order.

 

Example 1:

Input: strs = ["eat","tea","tan","ate","nat","bat"]

Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

Explanation:

There is no string in strs that can be rearranged to form "bat".
The strings "nat" and "tan" are anagrams as they can be rearranged to form each other.
The strings "ate", "eat", and "tea" are anagrams as they can be rearranged to form each other.
Example 2:

Input: strs = [""]

Output: [[""]]

Example 3:

Input: strs = ["a"]

Output: [["a"]]
"""

from collections import defaultdict
from typing import Counter, List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        so if a & b are anagrams, add them into one list
        loop starting from strs[0], wrap it into a list, add it to a outter list?
        or list/group all anagrams and then wrap all sub-lists together?
        """
        # try to use sort
        result = []
        for i in range(len(strs)):
            strs[i] = sorted(strs[i])
            for j in range(i+1, len(strs)):
                if strs[i] == strs[j]:
                    if strs[i] in result:
                        continue
                    result.append([strs[i], strs[j]])
            result.append(strs[i])

        print(result)
        return result
    
    def groupAnagrams2(self, strs: List[str]) -> List[List[str]]:
        result = []
        # hashmap for every word?
        for i in range(len(strs)):
            for j in range(i+1, len(strs)):
                if Counter(strs[i]) == Counter(strs[j]):
                    # result.append([strs[i], strs[j]])
                    if strs[i] in result[i]:
                        result[i].append(strs[j])
            result.append(strs[i])
        
        print(result)

    def groupAnagrams3(self, strs: List[str]) -> List[List[str]]:
        # do not use sorted()
        anagrams = defaultdict(strs)

        print(anagrams)



    








    def groupAnagrams4(self, strs: List[str]) -> List[List[str]]:
    
        result = []
        hashmap = {}
        for i in range(len(strs)):
            word = ''.join(sorted(strs[i]))
            if word not in hashmap:
                hashmap[word] = [strs[i]]
            else:
                hashmap[word].append(strs[i])

        for key in hashmap:
            result.append(hashmap[key])

        print(result)

    def groupAnagrams3(self, strs: List[str]) -> List[List[str]]:
        """
        so if a & b are anagrams, add them into one list
        loop starting from strs[0], wrap it into a list, add it to a outter list?
        or list/group all anagrams and then wrap all sub-lists together?
        """
        """
        Note after "copilot", use hashmap, then append the values(lists) into the final list
        """
        res = defaultdict(list)

        for str in strs:
            count = [0] * 26
            for c in str:
                count[ord(c) - ord("a")] += 1
            res[tuple(count)].append(str)
        
        return res.values()
        

        

            
        


solution = Solution()


sample_input = ["eat","tea","tan","ate","nat","bat"]
solution.groupAnagrams3(sample_input)