"""
DEC-27-2026
3964. Minimum Lights to Illuminate a Road

You are given an integer array lights of length n, representing positions 0 through n - 1 on a road.
For each position i:
If lights[i] = v, where v > 0, there is a working bulb at position i that illuminates every position 
from max(0, i - v) to min(n - 1, i + v), inclusive.
If lights[i] = 0, there is no working bulb at position i.
A position is visible if it is illuminated by at least one working bulb.
You may install additional bulbs at any positions. Each additional bulb installed at position j 
illuminates positions from max(0, j - 1) to min(n - 1, j + 1), inclusive.
Return the minimum number of additional bulbs required to make every position on the road visible.

Example 1:
Input: lights = [0,0,0,0]
Output: 2
Explanation:
One optimal placement is:
Install an additional bulb at position 1, illuminating positions [0, 1, 2].
Install an additional bulb at position 3, illuminating positions [2, 3].
Therefore, the minimum number of additional bulbs required is 2.

Example 2:
Input: lights = [0,0,0,2,0]
Output: 1
Explanation:
Since lights[3] = 2, the working bulb at position 3 illuminates positions [1, 2, 3, 4].
Installing an additional bulb at position 1 illuminates positions [0, 1, 2], making every position visible.
Therefore, the minimum number of additional bulbs required is 1.

Constraints:
1 <= n == lights.length <= 105
0 <= lights[i] <= n
"""

def min_lights(self, lights: list[int]) -> int:
    """
    BF-1st try
    scan array, update illuminiated areas to be "#" or sth.
    then scan the array again, for every 2-3 consec, add 1
    """
    n = len(lights)
    lights_copy = lights.copy()

    for pos, light in enumerate(lights):
        if light:
            # for illuminated in range(max(0, pos - light), min(n - 1, pos + light)):
            for illuminated in range(max(0, pos - light), min(n - 1, pos + light) + 1):
                lights_copy[illuminated] = "#"

    res = 0
    for pos in range(n):
        if lights_copy[pos] == 0:
            bulb_pos = min(n - 1, pos + 1)
            left = max(0, bulb_pos - 1)
            right = min(n - 1, bulb_pos + 1)
            for i in range(left, right + 1):
                lights_copy[i] = '#'
            
            res += 1


        # if lights_copy[pos] == lights_copy[pos - 1] == 0:
        #     lights_copy[pos] = "#"
        #     res += 1
    
    # if lights_copy[0] == 0: res += 1
    # if lights_copy[-1] == 0: res += 1

    return res


def min_lights_optimal(self, lights: list[int]) -> int:
    n = len(lights)
    diff = [0] * (n + 1)

    for pos, light in enumerate(lights):
        if light > 0:
            left = max(0, pos - light)
            right = min(n - 1, pos + light)
            diff[left] += 1
            diff[right + 1] -= 1
    
    for i in range(1, n):
        diff[i] += diff[i - 1]
    
    res = 0
    i = 0

    while i < n:
        if diff[i] > 0:
            i += 1
        else:
            res += 1
            i += 3
    
    return res