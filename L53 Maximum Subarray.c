// Given an integer array nums, find the contiguous subarray (containing at least one number) which has the largest sum and return its sum.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>


// Solution 1: Brute Force
int maxSubArrayBruteForce(int* nums, int numsSize) {

    int max = nums[0];
    for (int i = 0; i < numsSize; i++) {
        int sum = 0;
        for (int j = i; j < numsSize; j++) {
            sum += nums[j];
            if (sum > max) {
                max = sum;
            }
        }
    }
    return max;
}

// Solution 2: Dynamic Programming
int maxSubArrayDP(int* nums, int numsSize) {
    int max = nums[0];
    int sum = nums[0];
    for (int i = 1; i < numsSize; i++) {
        if (sum < 0) {
            sum = nums[i];
        } else {
            sum += nums[i];
        }
        if (sum > max) {
            max = sum;
        }
    }
    return max;
}

// Solution 3: Kadane's Algorithm - equivalent to DP
int maxSubArrayKadane(int* nums, int numsSize) {
    int max = nums[0];
    int sum = nums[0];
    for (int i = 1; i < numsSize; i++) {
        sum = sum > 0 ? sum + nums[i] : nums[i];
        max = max > sum ? max : sum;
    }
    return max;
}

// Solution 4: Divide and Conquer, pseudo code
/**
 * 1. If the array has only one element, return that element.
 * 2. Find the middle point of the array.
 * 3. Recursively find the maximum subarray sum in the left half and right half of the array.
 * 4. Find the maximum subarray sum that crosses the midpoint.
 * 5. The maximum subarray sum is the maximum of the three values found in steps 3 and 4.
*/

int main() {
    int nums[] = {-2,1,-3,4,-1,2,1,-5,4};
    int numSize = sizeof(nums) / sizeof(nums[0]);
    // int result = maxSubArrayBruteForce(nums, numSize);
    int result = maxSubArrayDP(nums, numSize);
    printf("%d\n", result);
    return 0;
}