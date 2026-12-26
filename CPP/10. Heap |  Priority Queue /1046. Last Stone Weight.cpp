/*
DEC-26-2026
1046. Last Stone Weight

You are given an array of integers stones where stones[i] is the weight of the ith stone.
On each turn, choose the two heaviest stones. If their weights are equal, destroy both;
otherwise, destroy the lighter stone and replace the heavier stone with their difference.
Return the weight of the last stone, or 0.

Example 1:
Input: stones = [2,7,4,1,8,1]
Output: 1

Example 2:
Input: stones = [1]
Output: 1
*/

#include <cassert>
#include <iostream>
#include <queue>
#include <vector>

using namespace std;

class Solution {
public:
    int lastStoneWeight(vector<int>& stones) {
        priority_queue<int> q;

        for (int stone : stones) {
            q.push(stone);
        }

        while (q.size() > 1) {
            int heavier = q.top();
            q.pop();

            int lighter = q.top();
            q.pop();

            if (heavier != lighter) {
                q.push(heavier - lighter);
            }
        }

        return q.empty() ? 0 : q.top();
    }
};

int main() {
    Solution solution;

    vector<int> stones1 = {2, 7, 4, 1, 8, 1};
    assert(solution.lastStoneWeight(stones1) == 1);

    vector<int> stones2 = {1};
    assert(solution.lastStoneWeight(stones2) == 1);

    vector<int> stones3 = {1, 1};
    assert(solution.lastStoneWeight(stones3) == 0);

    vector<int> stones4 = {1, 3};
    assert(solution.lastStoneWeight(stones4) == 2);

    vector<int> stones5 = {10, 10, 10};
    assert(solution.lastStoneWeight(stones5) == 10);

    cout << "All tests passed\n";
}
