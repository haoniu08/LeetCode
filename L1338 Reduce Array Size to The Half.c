/**
 * You are given an integer array arr. You can choose a set of integers and remove all the occurrences of these integers in the array.
 * Return the minimum size of the set so that at least half of the integers of the array are removed.
*/

/**
 * Example 1:
 * Input: arr = [3,3,3,3,5,5,5,2,2,7]
 * Output: 2
 * Explanation: Choosing {3,7} will make the new array [5,5,5,2,2] which has size 5 (i.e equal to half of the size of the old array).
 * Possible sets of size 2 are {3,5},{3,2},{5,2}.
 * Choosing set {2,7} is not possible as it will make the new array [3,3,3,3,5,5,5] which has a size greater than half of the size of the old array. 
*/

/**
 * Example 2:
 * Input: arr = [7,7,7,7,7,7]
 * Output: 1
 * Explanation: The only possible set you can choose is {7}. This will make the new array empty.
*/
#include <stdio.h>
#include <stdlib.h>

// Solution 1
int compare(const void *a, const void *b) {
    return *(int *)b - *(int *)a;
}

int minSetSize(int* arr, int arrSize) {
    int maxVal = 0;
    for (int i = 0; i < arrSize; i++) {
        if (arr[i] > maxVal) {
            maxVal = arr[i];
        }
    }
    
    // Frequency array
    int *freq = (int*)calloc(maxVal + 1, sizeof(int));
    for (int i = 0; i < arrSize; i++) {
        freq[arr[i]]++;
    }
    
    // Create an array to sort frequencies
    int *freqSorted = (int*)malloc(arrSize * sizeof(int));
    int count = 0;
    for (int i = 0; i <= maxVal; i++) {
        if (freq[i] > 0) {
            freqSorted[count++] = freq[i];
        }
    }
    
    // Sort frequencies in descending order
    qsort(freqSorted, count, sizeof(int), compare);
    
    int sum = 0, required = arrSize / 2, numElements = 0;
    for (int i = 0; i < count; i++) {
        sum += freqSorted[i];
        numElements++;
        if (sum >= required) break;
    }
    
    free(freq);
    free(freqSorted);
    
    return numElements;
}

// Solution 2
int cmp(const void *a, const void *b) {
    return (*(int*)b - *(int*)a);
}

int minSetSize(int* arr, int arrSize){
    int count[100001] = {0};
    int freq[arrSize + 1];
    int freqSize = 0;
    
    // Count the frequency of each number
    for (int i = 0; i < arrSize; i++) {
        count[arr[i]]++;
    }
    
    // Add the frequencies to the freq array
    for (int i = 0; i < 100001; i++) {
        if (count[i] > 0) {
            freq[freqSize++] = count[i];
        }
    }
    
    // Sort the freq array in descending order
    qsort(freq, freqSize, sizeof(int), cmp);
    
    // Remove the largest frequencies until the total count is at least half the size of the array
    int total = 0;
    int res = 0;
    for (int i = 0; i < freqSize; i++) {
        total += freq[i];
        res++;
        if (total >= arrSize / 2) {
            break;
        }
    }
    
    return res;
}