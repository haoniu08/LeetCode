from typing import List

class Solution:
    def plusOne(self, digits: List[int]) -> List:
        for i in range (5, 2, -1):
            print(i)

def main():
    solution = Solution()
    solution.plusOne([1, 2, 3])

if __name__ == "__main__":
    main()