/**
 * You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).
 * Find two lines that together with the x-axis form a container, such that the container contains the most water.
 * Return the maximum amount of water a container can store.
 * Notice that you may not slant the container.
*/

/**
 * Example 1:
 * Input: height = [1,8,6,2,5,4,8,3,7]
 * Output: 49
 * Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. 
 * In this case, the max area of water (blue section) the container can contain is 49.
 * 
 * Example 2:
 * Input: height = [1,1]
 * Output: 1
*/

// Solution 1: Brute Force (Time Complexity: O(n^2), Space Complexity: O(1))
#include <math.h>

int maxArea(int* height, int heightSize){
    int max_area = 0;
    for (int i = 0; i < heightSize; i++) {
        for (int j = i + 1; j < heightSize; j++) {
            int area = (j - i) * fmin(height[i], height[j]);
            max_area = fmax(max_area, area);
        }
    }
    return max_area;
}

// Solution 2: Two Pointer Approach (Time Complexity: O(n), Space Complexity: O(1))
// Run time could be briefly reduced if we write out own fmin and fmax functions
int maxArea(int* height, int heightSize){
    int maxArea = 0;
    int left = 0, right = heightSize - 1;
    while (left < right) {
        int area = (right - left) * fmin(height[left], height[right]);
        maxArea = fmax(maxArea, area);
        if (height[left] < height[right]) {
            left++;
        } else {
            right--;
        }
    }
    return maxArea;
}
