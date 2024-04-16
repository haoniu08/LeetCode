# CS 5008 Mock Interview

**Contents**
1. [Array Manipulation and Two Pointers](#array-manipulation-and-two-pointers)
    1. [LeetCode _53_ Maximum Subarray](#1-leetcode-53-maximum-subarray) - [link](https://leetcode.com/problems/maximum-subarray/)
        
        1st 23:00 14/04 
    
    2. [LeetCode _11_ Container with the Most Water](#2-leetcode-11-container-with-the-most-water) - [link](https://leetcode.com/problems/container-with-most-water/)

        1st 23:13 14/04
        
    3. [LeetCode _1338_ Reduce Array Size to Half](#3-leetcode-1338-reduce-array-size-to-half) - [link](https://leetcode.com/problems/reduce-array-size-to-the-half)
    
        1st 00:49 15/04
        
    4. [LeetCode _912_ Sort an Array](#4-leetcode-912-sort-an-array) - [link](https://leetcode.com/problems/sort-an-array/)

        1st 11:35 15/04
        

2. [Linked List Manipulations](#linked-list-manipulations)
    1. [LeetCode _147_ Insertion Sort List](#5-leetcode-147-insertion-sort-list) - [link](https://leetcode.com/problems/insertion-sort-list/)

        1st 18:47 15/04
    2. [LeetCode _82_ Remove Duplicates from Sorted List II](#6-leetcode-82-remove-duplicates-from-sorted-list-ii) - [link](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/)

        1st 22:34 15/04
    3. [LeetCode _148_ Sort List](#7-leetcode-148-sort-list) - [link](https://leetcode.com/problems/sort-list/)

        1st 00:03 16/04
    4. [LeetCode _109_ Convert Sorted List to Binary Search Tree](#8-leetcode-109-convert-sorted-list-to-binary-search-tree) - [link](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/)

3. [Binary Search Tree Operations](#binary-search-tree-operations)
    1. [LeetCode _98_ Validate Binary Search Tree](#9-leetcode-98-validate-binary-search-tree) - [link](https://leetcode.com/problems/validate-binary-search-tree/)

        1st 10:30 16/04
    2. [LeetCode _230_ Kth Smallest Element in a BST](#10-leetcode-230-kth-smallest-element-in-a-bst) - [link](https://leetcode.com/problems/kth-smallest-element-in-a-bst/)

        1st 11:25 16/04

4. [Merge Operations and External Sorting](#merge-operations-and-external-sorting)
    1. [LeetCode _2181_ Merge Nodes in Between Zeros](#11-leetcode-2181-merge-nodes-in-between-zeros) - [link](https://leetcode.com/problems/merge-nodes-in-between-zeros/)
    2. [LeetCode _23_ Merge k Sorted Lists](#12-leetcode-23-merge-k-sorted-lists) - [link](https://leetcode.com/problems/merge-k-sorted-lists/)


The 12 problems are categorized into 4 groups based on recommendations from GPT: 

> This categorization helps group problems by the nature of their solution in terms of data structures (like arrays, linked lists, and binary search trees) and algorithms (like sorting, merging, dynamic programming). Each category brings together problems that require similar thinking or strategies, which can be particularly useful for study and review.

# Array Manipulation and Two Pointers

## 1. LeetCode _53_ Maximum Subarray
Involves using dynamic programming or Kadane's algorithm to find the largest sum contiguous subarray.

https://leetcode.com/problems/maximum-subarray/

### Solution 1: Dynamic Programming
```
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
```
**Explanation:** The algorithm iterates through the array and keeps track of the maximum sum of subarrays ending at each index. If the sum becomes negative, it resets the sum to the current element. The maximum sum is updated if the current sum is greater than the maximum sum.


**Details:**

This C function, maxSubArrayDP, is designed to find the contiguous subarray within an array (containing at least one number) which has the largest sum. This is a common problem in computer science known as the Maximum Subarray Problem. The function uses a dynamic programming approach to solve this problem.

The function takes two parameters: a pointer to an integer array nums and an integer numsSize representing the size of the array.

At the start of the function, two integer variables max and sum are initialized to the first element of the array nums[0]. max is used to keep track of the maximum subarray sum found so far, while sum is used to keep track of the current subarray sum.

The function then enters a for loop that starts from the second element of the array (since the first element is already included in max and sum). For each element, it checks if the current sum is less than 0. If it is, it discards the current sum and starts a new subarray at the current element. This is because a negative sum will only decrease the total sum of any future subarray, so it's better to start a new subarray.

If the sum is not less than 0, it adds the current element to the sum. This is the process of extending the current subarray.

After updating the sum, it checks if the sum is greater than the current max. If it is, it updates max with the value of sum. This is how the function keeps track of the maximum subarray sum.

Finally, after the loop finishes, the function returns max, which is the maximum subarray sum.

**Complexity Analysis:**

This function has a time complexity of O(n), where n is the size of the input array, because it processes each element of the array exactly once. 

The space complexity of the maxSubArrayDP function is O(1), which means it uses a constant amount of space. This is because the function only uses a fixed number of variables and does not use any data structures that grow with the size of the input. The size of the input array does not affect the amount of memory used by the function.


### Solution 2: Kadane's Algorithm - Equivalent to DP
Psuedo code:
```
Initialize:
    max_so_far = 0
    max_ending_here = 0

Loop for each element in the array
  (a) max_ending_here = max_ending_here + a[i]
  (b) if(max_ending_here < 0)
            max_ending_here = 0
  (c) if(max_so_far < max_ending_here)
            max_so_far = max_ending_here
return max_so_far
```

Implementation:
```
int maxSubArrayKadane(int* nums, int numsSize) {
    int max = nums[0];
    int sum = nums[0];
    for (int i = 1; i < numsSize; i++) {
        // ternary expression
        sum = sum > 0 ? sum + nums[i] : nums[i];
        max = max > sum ? max : sum;
    }
    return max;
}
```

### Solution 3: Divide and Conquer
**Psuedo code:**

1. If the array has only one element, return that element.
2. Find the middle point of the array.
3. Recursively find the maximum subarray sum in the left half and right half of the array.
4. Find the maximum subarray sum that crosses the midpoint.
5. he maximum subarray sum is the maximum of the three values found in steps 3 and 4.

**Complexity Analysis:**

This approach has a time complexity of O(n log n), where n is the size of the input array. This is more than the O(n) time complexity of Kadane's algorithm, so the Divide and Conquer approach is less efficient in this case. However, it's a good example of how the problem can be solved using different algorithmic paradigms.

The space complexity of the divide and conquer approach for the Maximum Subarray Problem is O(log n), where n is the size of the input array. This is because the divide and conquer approach uses a recursive method to solve the problem. In each recursive call, the problem size is halved, and each recursive call is added to the call stack. The maximum depth of the recursion tree is log(n), and hence the space complexity is O(log n) due to the extra space required by the call stack for the recursive calls.

### Solution 4: Brute Force (Time Limit Exceeded)
```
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
```

**Complexity Analysis:**

The time complexity of this function is O(n^2), where n is the size of the input array. This is because for each element of the array, it potentially considers all other elements of the array as part of a subarray, leading to a quadratic number of operations.

The space complexity of this function is O(1), which means it uses a constant amount of space. This is because the function only uses a fixed number of variables and does not use any data structures that grow with the size of the input. The size of the input array does not affect the amount of memory used by the function.

## 2. LeetCode _11_ Container with the Most Water

Involves using a two-pointer technique to find the maximum area that can be formed between the vertical lines.

https://leetcode.com/problems/container-with-most-water/

### Solution 1: Two Pointer Approach
```
int maxArea(int* height, int heightSize) {
    int max = 0;
    int left = 0;
    int right = heightSize - 1;
    while (left < right) {
        int area = (right - left) * fmin(height[left], height[right]);
        max = fmax(max, area);
        if (height[left] < height[right]) {
            left++;
        } else {
            right--;
        }
    }
}
```
**Explanation:**

This C function, maxArea, is a solution to the problem of finding the maximum area of a container that can be formed by the vertical lines represented by the array height. The problem is also known as the "Container With Most Water" problem.

The function takes two parameters: a pointer to an integer array height and an integer heightSize representing the size of the array.

The function uses a two-pointer approach to solve the problem. It initializes two pointers, left and right, to the start and end of the array, respectively, and maxArea to 0.

Then, it enters a loop that continues as long as left is less than right. Inside the loop, it calculates the area of the container formed by the lines at left and right by multiplying the distance between them (right - left) by the height of the shorter line fmin(height[left], height[right]). This is based on the fact that the area of a rectangle is width times height, and in this case, the height is limited by the shorter line.

The function then updates maxArea with the maximum of the current maxArea and the newly calculated area.

Next, it decides which pointer to move. If the line at left is shorter than the line at right, it increments left, otherwise, it decrements right. This is based on the observation that moving the pointer at the shorter line could potentially increase the area, while moving the pointer at the taller line would only decrease the area or keep it the same.

Finally, after the loop finishes, the function returns maxArea, which is the maximum area of a container that can be formed by the lines.

**Complexity Analysis:**

The **time complexity** of this function is O(n), where n is the size of the input array. This is because it potentially visits each element of the array once.

The **space complexity** of this function is O(1), which means it uses a constant amount of space. This is because the function only uses a fixed number of variables and does not use any data structures that grow with the size of the input. The size of the input array does not affect the amount of memory used by the function.

**Two-pointer vs. brute force:**

**How does the two-pointer approach reduces the time complexity from O(n^2) to O(n) by eliminating the pairs that do not need to be considered?**

In the two-pointer approach, we start with the widest possible container, i.e., the one using the first and the last line. Then, we move the pointers inward, always choosing to move the shorter line.

The key insight here is that moving the pointer at the taller line inward would not help. This is because the height of a container is limited by its shorter line. Therefore, moving the pointer at the taller line inward would not increase the height of the container, and it would decrease the width, thus reducing the possible area.

On the other hand, moving the pointer at the shorter line inward could potentially increase the height of the container, and even though it decreases the width, there's a chance that the increase in height would lead to a larger area.

Therefore, by always moving the pointer at the shorter line, we are effectively eliminating the pairs that don't need to be checked, because they would not lead to a larger area. This is how the two-pointer approach ensures that unnecessary pairs are eliminated, reducing the time complexity from O(n^2) in the brute force approach to O(n).

**N.B.**

The run time could be briefly reduced if we write our own fmin and fmax functions, as the standard library functions may have some overhead.

### Solution 2: Brute Force (Time Limit Exceeded)
```
int maxArea(int* height, int heightSize) {
    int max_area = 0;
    for (int i = 0; i < heightSize; i++) {
        for (int j = i + 1; j < heightSize; j++) {
            int area = (j - i) * fmin(height[i], height[j]);
            max_area = fmax(max_area, area);
        }
    }
    return max_area;
}
```

## 3. LeetCode _1338_ Reduce Array Size to Half
Requires array manipulation and hash mapping to determine the minimum set of numbers that need to be removed to reduce the array size by half.

https://leetcode.com/problems/reduce-array-size-to-the-half

### Solution 1: Frequency Counting and Sorting
```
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
```

**Explanation:**

This C code is a solution to the problem "Reduce Array Size to The Half" (LeetCode 1338). The goal of the problem is to find the minimum number of elements that need to be removed from an array such that at least half of the integers in the array are removed.

The function `minSetSize` takes an array and its size as input. It returns the minimum number of unique elements that need to be removed to achieve the goal.

The function `compare` is a comparator function used by the `qsort` function to sort an array in descending order. It takes two generic pointers as arguments, casts them to integer pointers, and subtracts the value pointed to by `a` from the value pointed to by `b`.

In `minSetSize`, the first loop finds the maximum value in the array. This is used to create a frequency array freq of size maxVal + 1, where freq[i] is the number of occurrences of i in the array.

The second loop populates the frequency array by incrementing freq[arr[i]] for each i from 0 to arrSize - 1.

A second array freqSorted is then created to store the frequencies in descending order. The third loop populates freqSorted with the frequencies from freq that are greater than zero.

The qsort function is then used to sort freqSorted in descending order using the compare function.

The fourth loop calculates the sum of the frequencies in freqSorted and increments a counter numElements. This loop continues until the sum is greater than or equal to half the size of the array, at which point the loop breaks.

Finally, the function frees the memory allocated for freq and freqSorted, and returns numElements, which is the minimum number of unique elements that need to be removed from the array.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of the solution is O(n log n) mainly due to the sorting step. Here's why:

1. Counting the frequency of each number in the array takes O(n) time, where n is the size of the array. This is because we're doing a constant amount of work for each element in the array.

2. Sorting the frequency array takes O(m log m) time, where m is the number of unique elements in the array. In the worst case, all elements are unique, so m = n. The time complexity of sorting is typically O(n log n), where n is the number of elements being sorted.

3. The final step of iterating over the sorted frequencies and adding them up until the sum is at least half the size of the array takes O(m) time, which is O(n) in the worst case.

So, the overall time complexity is O(n) + O(n log n) + O(n), which simplifies to O(n log n) because O(n log n) is the dominant term.

**Space Complexity:**

The space complexity of the solution is O(n) because of the additional arrays we're using to store the frequencies:

1. The frequency array has a size equal to the maximum value in the input array. In the worst case, this could be as large as n.

2. The sorted frequency array has a size equal to the number of unique elements in the input array. In the worst case, all elements are unique, so this array also has a size of n.

So, the overall space complexity is O(n) + O(n), which simplifies to O(n).


### Solution 2
```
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
```

**Explanation:**

cmp & qsort: The cmp function is a comparator function used by the qsort function to sort an array in descending order. It takes two generic pointers as arguments, casts them to integer pointers, and subtracts the value pointed to by b from the value pointed to by a. This results in sorting the array in descending order.

The cmp function is designed to compare two elements (in this case, integers). It's used by qsort to determine the order in which elements should appear after sorting.

 - Parameters
    a and b are pointers to the elements being compared. The type const void* means these pointers are generic, allowing qsort to work with any data type.
- Return Value
    cmp returns an integer that affects the sorting:
    - Negative: If the result of (*(int*)b - *(int*)a) is negative, it means the value pointed to by b is less than that pointed to by a. Since you're subtracting a from b, a negative result implies a is greater than b.
    - Zero: If the result is zero, it means both elements are equal.
    - Positive: A positive result implies that a is less than b.
- Effect in Sorting
    - By returning (*(int*)b - *(int*)a), you ensure the array is sorted in descending order. This is because when a is larger than b, a positive number is returned, making qsort place a before b, which is the reverse of the usual ascending order.

- Usage in Your Code
    In your specific implementation, the cmp function is used to sort the freq array, which stores the frequencies of elements from the original array. Sorting freq in descending order is crucial for the problem's goal, which is to reduce the array size to the half by removing as few elements with the highest frequencies as possible. By sorting frequencies in descending order, you can start removing elements from the array beginning with the most frequent, achieving the goal more efficiently.

1. Frequency Counting:
    - The code initializes an array count of size 100001 (assuming the problem constraints define numbers in the range [1, 100000]) to store the frequency of each integer in the input array arr.
    - It iterates over the input array arr, using the value of each element as an index to increment the corresponding entry in count.
2. Building the Frequency Array:
    - It initializes an array freq to hold the frequencies of each distinct element observed in arr.
    - It then scans the count array and for each non-zero frequency, it adds that frequency to freq.
3. Sorting:
    - The array freq is sorted in descending order using qsort with a comparator function cmp. This function sorts numbers based on their values in descending order (*(int*)b - *(int*)a), which ensures that larger frequencies come first.
4. Determining the Result:
    - The sorted freq array is then processed to find the smallest set of numbers that, when removed, will result in removing at least half of the total elements in arr.
    - It initializes total to keep a running total of elements removed and res to count how many distinct numbers are needed.
    - It iterates through the sorted frequencies, adding each frequency to total and incrementing res until total reaches or exceeds half of arrSize.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of this implementation is O(n log n), where n is the size of the input array. This is because the function first iterates over the array to count the frequency of each number, which takes O(n) time. Then, it sorts the frequency array, which takes O(n log n) time. Finally, it iterates over the sorted frequency array to find the minimum number of sets that need to be removed, which takes O(n) time. Therefore, the overall time complexity is dominated by the sorting operation, making it O(n log n).

**Space Complexity:**

The space complexity of this implementation is O(n), where n is the size of the input array. This is because the function uses a count array of fixed size 100001 and a frequency array of size equal to the input array size plus one to store the frequencies of the numbers. Therefore, the space complexity is linear in the size of the input array.


## 4. LeetCode _912_ Sort an Array 
Involves implementing a sorting algorithm that meets certain time and space complexity requirements. 

https://leetcode.com/problems/sort-an-array/

### Solution 1: Merge Sort
```
void merge(int *nums, int left, int mid, int right) {
    int n1 = mid - left + 1;
    int n2 = right - mid;
    int L[n1], R[n2];

    for (int i = 0; i < n1; i++)
        L[i] = nums[left + i];
    for (int j = 0; j < n2; j++)
        R[j] = nums[mid + 1 + j];

    int i = 0, j = 0, k = left;
    while (i < n1 && j < n2) {
        if (L[i] <= R[j]) {
            nums[k++] = L[i++];
        } else {
            nums[k++] = R[j++];
        }
    }

    while (i < n1) {
        nums[k++] = L[i++];
    }
    while (j < n2) {
        nums[k++] = R[j++];
    }
}

void mergeSort(int *nums, int left, int right) {
    if (left < right) {
        int mid = left + (right - left) / 2;
        mergeSort(nums, left, mid);
        mergeSort(nums, mid + 1, right);
        merge(nums, left, mid, right);
    }
}


int* sortArray(int* nums, int numsSize, int* returnSize) {
    *returnSize = numsSize;
    mergeSort(nums, 0, numsSize - 1);
    
    // Allocate memory for the returned array
    int* result = (int*)malloc(numsSize * sizeof(int));
    // Copy the sorted elements into the new array
    for (int i = 0; i < numsSize; i++) {
        result[i] = nums[i];
    }
    
    return result;    
}
```

**Explanation:**

The provided code is an implementation of the Merge Sort algorithm in C. Merge Sort is a divide-and-conquer algorithm that works by recursively dividing the array into two halves, sorting them, and then merging them back together in sorted order.

The merge function takes a pointer to the array (nums), and three indices (left, mid, right) that represent a subarray of nums. The subarray is divided into two halves: L (from left to mid) and R (from mid+1 to right). These halves are copied into temporary arrays L and R. The function then merges these two halves back into nums in sorted order. The merging is done by repeatedly taking the smaller of the first elements of L and R and moving it to nums.

The mergeSort function is the main function that implements the Merge Sort algorithm. It takes a pointer to the array (nums), and two indices (left, right) that represent a subarray of nums. If left is less than right, it calculates the middle index mid, recursively sorts the two halves (nums[left..mid] and nums[mid+1..right]), and then merges them back together.

The sortArray function is a helper function that sets up the initial call to mergeSort. It takes a pointer to the array (nums), the size of the array (numsSize), and a pointer to an integer (returnSize). It sets *returnSize to numsSize, sorts nums by calling mergeSort(nums, 0, numsSize - 1), and then returns nums. This function is useful when you want to sort an array but you don't care about the indices of the sorted subarray, you just want the whole array sorted.

**Complexity Analysis:**

**Time Complexity**

The time complexity of Merge Sort is O(n log n) in all cases (best, average, and worst) as the array is always divided into two halves and these halves are recursively sorted and merged.

**Space Complexity**

The space complexity of Merge Sort is O(n) because an extra space of this size is needed for the temporary array used for merging.


### Solution 2: Heap Sort
```
void swap(int* a, int* b) {
    int t = *a;
    *a = *b;
    *b = t;
}

void heapify(int arr[], int n, int i) {
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < n && arr[left] > arr[largest])
        largest = left;

    if (right < n && arr[right] > arr[largest])
        largest = right;

    if (largest != i) {
        swap(&arr[i], &arr[largest]);
        heapify(arr, n, largest);
    }
}

void heapSort(int arr[], int n) {
    for (int i = n / 2 - 1; i >= 0; i--)
        heapify(arr, n, i);

    for (int i = n - 1; i >= 0; i--) {
        swap(&arr[0], &arr[i]);
        heapify(arr, i, 0);
    }
}

int* sortArray(int* nums, int numsSize, int* returnSize){
    *returnSize = numsSize;
    heapSort(nums, numsSize);
    
    // Allocate memory for the returned array
    int* result = (int*)malloc(numsSize * sizeof(int));
    // Copy the sorted elements into the new array
    for (int i = 0; i < numsSize; i++) {
        result[i] = nums[i];
    }
    
    return result;
}
```

**Explanation:**

The provided code is an implementation of the Heap Sort algorithm in C. Heap Sort is an efficient comparison-based sorting algorithm that works by transforming the array into a binary heap structure, and then repeatedly removing the maximum element from the heap and placing it at the end of the sorted part of the array.

The swap function is a helper function that swaps the values of two integers. It takes pointers to the integers to be swapped, saves the value of the first integer in a temporary variable t, and then overwrites the first integer with the value of the second and the second integer with the value saved in t.

The heapify function is a key part of the Heap Sort algorithm. It takes an array arr, its size n, and an index i, and rearranges the elements of arr to ensure that the subtree rooted at i is a max heap, i.e., the value at i is greater than or equal to the values at its children, and the subtrees rooted at the children are max heaps. If the value at i is less than the value at one of its children, it swaps these values and recursively heapifies the child's subtree.

The heapSort function implements the Heap Sort algorithm. It first transforms arr into a max heap by calling heapify for each node of the binary tree represented by arr from bottom to top. Then, it repeatedly swaps the first element of arr (the maximum element in the heap) with the last element of the unsorted part of arr, decreases the size of the unsorted part by one, and sifts down the new first element to its proper position in the heap.

The sortArray function is a helper function that sets up the initial call to heapSort. It takes a pointer to the array (nums), the size of the array (numsSize), and a pointer to an integer (returnSize). It sets *returnSize to numsSize, sorts nums by calling heapSort(nums, numsSize), and then returns nums. This function is useful when you want to sort an array but you don't care about the indices of the sorted subarray, you just want the whole array sorted.

**Complexity Analysis:**

**Time Complexity**

The time complexity of Heap Sort is O(n log n) in all cases (best, average, and worst) as the array is first transformed into a heap (which takes O(n) time), and then n-1 elements are extracted from the heap (which takes O(log n) time per extraction).

**Space Complexity** 

The space complexity of Heap Sort is O(1) because it is an in-place sorting algorithm and does not require any extra space for sorting.

### Comparison of Merge Sort and Heap Sort

While both algorithms have the same time complexity, they have different space complexities. Merge Sort requires O(n) extra space, while Heap Sort is an in-place sorting algorithm and requires O(1) extra space. Therefore, if memory space is a concern, Heap Sort could be a better choice.

However, Merge Sort has the advantage of being stable (i.e., it maintains the relative order of equal elements), while Heap Sort is not stable. So if stability is a requirement, Merge Sort would be a better choice.

In terms of performance, Merge Sort tends to be faster in practice on many machines, because it has good cache performance and can be easily parallelized. Heap Sort, on the other hand, has poor cache performance but has the advantage of being in-place.


# Linked List Manipulations

## 5. LeetCode _147_ Insertion Sort List
Medium: Straightforward application of insertion sort to a linked list.

https://leetcode.com/problems/insertion-sort-list/

> Given the head of a singly linked list, sort the list using insertion sort, and return the sorted list's head. 
>
>The steps of the insertion sort algorithm:
>
>1. Insertion sort iterates, consuming one input element each repetition and growing a sorted output list.
>2. At each iteration, insertion sort removes one element from the input data, finds the location it belongs within the sorted list and inserts it there.
>3. It repeats until no input elements remain.

### Solution 1: Insertion Sort
```
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */

struct ListNode* insertionSortList(struct ListNode* head) {
    // If the list is empty or has only one element, return the list
    if (!head || !head->next) {
        return head;
    }

    // Create a temporary node to store the sorted list
    struct ListNode* temp = (struct ListNode*)malloc(sizeof(struct ListNode));
    temp->next = head;
    struct ListNode* current = head->next;
    struct ListNode* prev = head;

    while (current) {
        if (prev->val <= current->val) {
            prev = current;
            current = current->next;
        } else {
            struct ListNode* prevTemp = temp;
            struct ListNode* currentTemp = temp->next;

            while (current->val > currentTemp->val) {
                prevTemp = currentTemp;
                currentTemp = currentTemp->next;
            }

            prev->next = current->next;
            current->next = currentTemp;
            prevTemp->next = current;
            current = prev->next;
        }
    }

    struct ListNode* newHead = temp->next;
    free(temp);
    return newHead;
}
```

**Explanation:**

The function `insertionSortList` sorts a singly-linked list using the insertion sort algorithm. 

It takes a pointer to the head of the list as an argument. If the list is empty or contains only one node, the function simply returns the head of the list, as it is already sorted.

If the list contains more than one node, the function creates a temporary node `temp` and sets its `next` pointer to the head of the list. The `current` and `prev` pointers are initialized to point to the second node and the head of the list, respectively.

The function then enters a loop that continues until `current` becomes `NULL`. Inside the loop, if the value of the node pointed to by `prev` is less than or equal to the value of the node pointed to by `current`, the function moves the `prev` and `current` pointers one step forward in the list.

If the value of the node pointed to by `prev` is greater than the value of the node pointed to by `current`, the function enters another loop to find the correct position to insert the `current` node in the already sorted part of the list. This is done by initializing two pointers `prevTemp` and `currentTemp` to `temp` and `temp->next`, respectively, and moving them forward until `current->val` is no longer greater than `currentTemp->val`.

Once the correct position is found, the `current` node is removed from its current position and inserted at the correct position in the sorted part of the list. The `current` pointer is then updated to point to the next node in the unsorted part of the list.

After the loop ends, the function sets `newHead` to `temp->next`, which is the head of the sorted list. The temporary node `temp` is then freed, and the function returns `newHead`, which is the head of the sorted list.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of the insertion sort algorithm is O(n^2), where n is the number of nodes in the linked list. This is because in the worst-case scenario, for each node in the list, we may have to traverse all the previous nodes to find its correct position in the sorted part of the list. This gives us a total of 1 + 2 + 3 + ... + n = n*(n+1)/2 comparisons, which simplifies to O(n^2).

**Space Complexity:**

The space complexity of the algorithm is O(1), which means it uses constant extra space. This is because the sorting is done in-place, i.e., no additional data structures are used that grow with the input size. The only extra space used is a few variables for pointers, which does not change with the size of the input list.

### Solution 2: Insertion Sort with encapsulation
```
struct ListNode* insertSorted(struct ListNode* head, struct ListNode* nodeToInsert) {
    if (head == NULL || head->val >= nodeToInsert->val) {
        nodeToInsert->next = head;
        return nodeToInsert;
    }

    struct ListNode* current = head;
    while (current->next != NULL && current->next->val < nodeToInsert->val) {
        current = current->next;
    }

    nodeToInsert->next = current->next;
    current->next = nodeToInsert;
    return head;
}

// Function to perform insertion sort on the linked list
struct ListNode* insertionSortList(struct ListNode* head) {
    struct ListNode* sorted = NULL;
    struct ListNode* current = head;
    struct ListNode* next = NULL;

    while (current != NULL) {
        next = current->next; // Store the next item to be processed before rearranging

        // Insert current in sorted linked list
        sorted = insertSorted(sorted, current);

        // Move to next node
        current = next;
    }

    return sorted;
}
```

**Explanation:**

The provided code is an implementation of the insertion sort algorithm on a singly linked list in C. It consists of two functions: insertSorted and insertionSortList.

The insertSorted function is a helper function that inserts a node (nodeToInsert) into the correct position in a sorted linked list (head). It takes two parameters: a pointer to the head of the sorted linked list and a pointer to the node to be inserted.

The function first checks if the list is empty (head == NULL) or if the value of the node to be inserted is less than or equal to the value of the head node (head->val >= nodeToInsert->val). If either condition is true, it inserts the node at the beginning of the list and returns it as the new head.

If neither condition is true, it iterates through the list until it finds a node whose value is greater than or equal to the value of the node to be inserted, or until it reaches the end of the list. It then inserts the node before this node (or at the end of the list if no such node was found) and returns the head of the list.

The insertionSortList function performs the insertion sort on the linked list. It initializes a new list (sorted) to store the sorted nodes, and iterates through the original list (head), removing each node and inserting it into the correct position in the sorted list using the insertSorted function.

It uses a next pointer to store the next node to be processed before rearranging the links, as the current->next link is modified during the insertion process. After all nodes have been processed, it returns the head of the sorted list.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of the insertion sort algorithm on a linked list is O(n^2), where n is the number of nodes in the list. This is because in the worst-case scenario, for each node in the list, the algorithm may need to traverse all the previously sorted nodes to find the correct position for the current node.

**Space Complexity:**

The space complexity of this implementation is O(1), which means it uses constant extra space. This is because the algorithm sorts the nodes in place and does not use any additional data structures that scale with the size of the input. The extra space used for the current and next pointers does not change with the size of the list, so it is constant.

### Edge Cases
1. Empty List:
    
    The function should handle an empty list (i.e., when the input head is NULL). The expected output for an empty list is also NULL.

2. Single Element List: 
    
    A list with only one node should simply return the node itself without any modifications. This tests whether the function can handle minimal input without unnecessary operations.

3. List with Two Elements:
    - Already Sorted: This checks if the algorithm correctly identifies that no changes are needed.
    - Not Sorted: It checks if the algorithm can swap two nodes properly.

4. All Elements the Same: A list where all elements have the same value should not be altered by the sort, as they are already in a trivially sorted order. This can help verify if the algorithm is needlessly rearranging nodes that are equal.

5. Sorted List: Inputting a list that is already sorted (e.g., 1 → 2 → 3 → 4) ensures the algorithm doesn't perform unnecessary swaps or operations, which can impact performance.

6. Reverse Sorted List: This is a critical case for insertion sort, as it represents the worst-case scenario (e.g., 4 → 3 → 2 → 1). The algorithm should be able to handle this efficiently within its complexity constraints, turning the list into 1 → 2 → 3 → 4.

7. List with Negative and Positive Numbers: A list containing both negative and positive numbers (e.g., -1 → 3 → -2 → 5 → 0) tests the algorithm's ability to handle a range of values and correctly sort them in ascending order.

8. List with Large Size: Although more of a performance test than an edge case, running the algorithm on a list with a large number of nodes can provide insight into its efficiency and practical runtime behavior.


## 6. LeetCode _82_ Remove Duplicates from Sorted List II
Medium: Requires careful manipulation of linked list pointers. Remove all nodes that have duplicate values, leaving only distinct values from the original list.

https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/

### Solution 1
```
struct ListNode* deleteDuplicates(struct ListNode* head) {
    if (!head || !head->next) {
        return head;
    }

    struct ListNode* temp = (struct ListNode*)malloc(sizeof(struct ListNode));
    temp->next = head;
    struct ListNode* prev = temp;
    // struct ListNode* head = head;

    while (head) {
        while (head->next && head->val == head->next->val) {
            head = head->next;
        }

        if (prev->next == head) {
            prev = head;
        } else {
            prev->next = head->next;
        }

        head = head->next;
    }

    return temp->next;
}
```

**Explanation:**

The provided code contains two solutions for a function named `deleteDuplicates` that removes all duplicates from a sorted linked list. The function takes as input a pointer to the head of the list and returns a pointer to the head of the list after duplicates have been removed.

1. The function begins by checking if the list is empty or contains only one node (`if (!head || !head->next)`). If either condition is true, it returns the list as is, since a list with zero or one node cannot contain duplicates.

2. Next, the function creates a new node (`temp`) and sets its `next` pointer to the head of the list. This `temp` node acts as a dummy head node, a common technique used in linked list problems to simplify edge cases. The `prev` pointer is set to this `temp` node. 

    The temp node is a dummy node that is used to simplify the handling of edge cases in the linked list, particularly when the head node might be removed due to being a duplicate. By setting temp->next to head, we are essentially placing the temp node before the head of the list.

    The prev pointer is used to keep track of the node preceding the current node (head) in the list. Initially, this is the temp node, so prev is set to temp.

    As we traverse the list, prev will always point to the node before head. This is useful when we find duplicates and want to remove them: we can simply adjust the next pointer of prev to skip over the duplicates. Since prev is always one step behind head, it allows us to easily modify the links to exclude the duplicate nodes.

3. The function then enters a loop that continues as long as there are nodes left in the list (`while (head)`). Inside this loop, it enters a nested loop that skips over any consecutive nodes with the same value (`while (head->next && head->val == head->next->val)`). This is where duplicates are identified.

4. After the nested loop, the function checks if `prev->next` is equal to `head`. If they are equal, it means that `head` did not move in the nested loop, so the current node is unique and `prev` is moved to `head`. If they are not equal, it means that `head` did move in the nested loop, so there were duplicates of the current node. In this case, `prev->next` is set to `head->next`, effectively skipping over all the duplicates.

    The condition prev->next == head is used to check if the head pointer has moved during the inner loop that checks for duplicates. If prev->next is still equal to head after that loop, it means head hasn't moved, indicating that no duplicates of the current node were found.

    In this case, we move prev to head (prev = head) because we're done processing the current node and we're moving to the next node in the next iteration of the outer loop.

    If prev->next is not equal to head, it means head has moved during the inner loop, indicating that there were duplicates of the current node. In this case, we want to remove these duplicates from the list. We do this by setting prev->next to head->next, which effectively skips over the duplicates. This works because head has moved to the node after the duplicates, so head->next is the node after the duplicates. By setting prev->next to head->next, we're adjusting the links in the list to exclude the duplicates.

    After this, head is moved to the next node (head = head->next) and the process repeats for the next node.

5. Finally, `head` is moved to the next node (`head = head->next`) and the loop continues with the next node.

6. After the loop, the function returns `temp->next`, which is the head of the list with all duplicates removed. The `temp` node was a dummy node, so `temp->next` is the real head of the list.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of this function is O(n), where n is the number of nodes in the linked list. This is because the function traverses the list once, visiting each node exactly once. Even though there are nested while loops, the inner while loop only runs when there are consecutive nodes with the same value, and these nodes are skipped in the outer while loop. Therefore, each node is visited only once, resulting in a linear time complexity.

**Space Complexity:**

The space complexity of the function is O(1), which means it uses constant extra space. This is because the function does not use any additional data structures that grow with the size of the input list. The only extra space used is a few variables for pointers, which does not change with the size of the input list.

### Solution 2
```
struct ListNode* deleteDuplicates(struct ListNode* head) {
    if (!head || !head->next) {
        return head;
    }

    // Create a sentinel node
    struct ListNode dummy;
    dummy.val = 0;
    dummy.next = head;

    // Predecessor is the last node before the sublist of duplicates
    struct ListNode* pred = &dummy;

    while (head != NULL) {
        // If it's a beginning of duplicates sublist
        // skip all duplicates
        if (head->next != NULL && head->val == head->next->val) {
            // Move to the end of duplicates sublist
            while (head->next != NULL && head->val == head->next->val) {
                head = head->next;
            }
            // Skip all duplicates
            pred->next = head->next;
        } else {
            // Otherwise, move predecessor
            pred = pred->next;
        }

        // Move forward
        head = head->next;
    }
    
    return dummy.next;
}
```
### Edge Cases
1. List with all duplicates:
    
    The function should correctly handle a list where all the nodes have the same value. In this case, the function should return NULL as all nodes are duplicates.

2. List with no duplicates:

    The function should return the same list if it contains no duplicates.

## 7. LeetCode _148_ Sort List
Medium: Implementing a merge sort on a linked list; higher complexity due to the requirement for O(n logn) time complexity with constant space.

https://leetcode.com/problems/sort-list/

### Solution 1: Merge Sort
```
struct ListNode* merge(struct ListNode* left, struct ListNode* right) {
    struct ListNode *temp = (struct ListNode *)malloc(sizeof(struct ListNode));
    struct ListNode *cur = temp;
    while (left != NULL && right != NULL) {
        if (left->val < right->val) {
            cur->next = left;
            left = left->next;
        } else {
            cur->next = right;
            right = right->next;
        }
        cur = cur->next;
    }
    cur->next = left != NULL ? left : right;
    return temp->next;
}

struct ListNode* sortList(struct ListNode* head) {
    if (head == NULL || head->next == NULL) {
        return head;
    }
    struct ListNode *slow = head;
    struct ListNode *fast = head->next;
    while (fast != NULL && fast->next != NULL) {
        slow = slow->next;
        fast = fast->next->next;
    }
    struct ListNode *right = sortList(slow->next);
    slow->next = NULL;
    struct ListNode *left = sortList(head);
    return merge(left, right);
}
```

**Explanation:**

This code is implementing a sorting algorithm known as Merge Sort on a linked list. Merge Sort is a divide-and-conquer algorithm that works by dividing the unsorted list into n sublists, each containing one element (a list of one element is considered sorted), and then repeatedly merging sublists to produce new sorted sublists until there is only one sublist remaining.

The `merge` function takes two sorted linked lists (`left` and `right`) and merges them into one sorted list. It creates a new node `dummy` to serve as the head of the sorted list. It then enters a loop that continues until either `left` or `right` becomes `NULL`. Inside the loop, it compares the values of the nodes pointed to by `left` and `right`, and adds the node with the smaller value to the sorted list. It then moves the pointer (`left` or `right`) forward. After the loop, it adds the remaining nodes from `left` or `right` (whichever is not `NULL`) to the sorted list. Finally, it returns the sorted list.

The `sortList` function sorts a linked list using the Merge Sort algorithm. If the list is empty or contains only one node, it simply returns the list as it is already sorted. Otherwise, it uses the slow-and-fast pointer technique to find the middle of the list. It then recursively sorts the two halves of the list, and merges them into one sorted list using the `merge` function.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of this implementation is O(n log n), where n is the number of nodes in the linked list. This is because the sortList function is a divide-and-conquer algorithm that splits the list into two halves, recursively sorts each half, and then merges the two sorted halves back together. Each of these steps takes O(n) time, and since the list is being repeatedly halved, there are log n levels of recursion.

**Space Complexity:**

The space complexity of this implementation is O(log n), where n is the number of nodes in the linked list. This is because of the space required for the recursion stack in the sortList function. Since the list is being repeatedly halved, there are log n levels of recursion, so the maximum depth of the recursion stack is log n. Each level of recursion requires a constant amount of space, so the total space complexity is O(log n).

## 8. LeetCode _109_ Convert Sorted List to Binary Search Tree
Medium: Involves extra steps and understanding of depth-first search algorithms to convert the list to a balanced BST.

https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/

### Solution 1: Recursion (Divide and Conquer)
```
struct ListNode* findMiddle(struct ListNode* head) {
    struct ListNode* slow = head;
    struct ListNode* fast = head;
    struct ListNode* prev = NULL;

    while (fast != NULL && fast->next != NULL) {
        prev = slow;
        slow = slow->next;
        fast = fast->next->next;
    }

    if (prev != NULL) {
        prev->next = NULL;  // Split the list
    }

    return slow;
}

// Function to convert sorted linked list to a height balanced BST
struct TreeNode* sortedListToBST(struct ListNode* head) {
    if (head == NULL) {
        return NULL;
    }
    if (head->next == NULL) {
        struct TreeNode* node = (struct TreeNode*)malloc(sizeof(struct TreeNode));
        node->val = head->val;
        node->left = NULL;
        node->right = NULL;
        return node;
    }

    struct ListNode* mid = findMiddle(head);
    struct TreeNode* root = (struct TreeNode*)malloc(sizeof(struct TreeNode));
    root->val = mid->val;
    root->left = sortedListToBST(head);
    root->right = sortedListToBST(mid->next);

    return root;
}
```

**Explanation:**

The provided code is a C implementation for converting a sorted linked list into a height-balanced binary search tree (BST).

The findMiddle function is used to find the middle node of a linked list. It uses the slow and fast pointer technique, where the slow pointer moves one step at a time and the fast pointer moves two steps at a time. By the time the fast pointer reaches the end of the list, the slow pointer will be at the middle. The function also keeps track of the previous node of the slow pointer so that it can split the list into two halves at the middle. If the list has an even number of nodes, the function returns the second of the two middle nodes.

The sortedListToBST function is the main function that converts a sorted linked list into a height-balanced BST. If the list is empty (i.e., the head is NULL), it returns NULL. If the list contains only one node, it creates a new tree node with the same value and returns it. Otherwise, it finds the middle node of the list, creates a new tree node with the same value, and recursively converts the two halves of the list into left and right subtrees. The function then returns the root of the BST.

This approach ensures that the BST is height-balanced because at each recursive step, it chooses the middle node of the list to be the root of the subtree, ensuring that the number of nodes in the left and right subtrees differ by at most one.

**Divide and Conquer Approach:**

This implementation uses a divide and conquer approach.

The sortedListToBST function works by dividing the problem of converting a sorted linked list into a height-balanced BST into smaller subproblems, solving each subproblem independently, and combining the results.

The division is done by finding the middle node of the list using the findMiddle function. The list is then split into two halves at the middle node. Each half of the list is a smaller subproblem that is solved independently by making a recursive call to sortedListToBST.

The results of the subproblems are combined by creating a new tree node for the middle node and making it the root of a subtree. The left and right subtrees are the results of the recursive calls for the two halves of the list.

This divide and conquer approach ensures that the BST is height-balanced, because at each recursive step, the middle node of the list is chosen to be the root of the subtree, ensuring that the number of nodes in the left and right subtrees differ by at most one.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of this implementation is O(n log n), where n is the number of nodes in the linked list. This is because the sortedListToBST function is a divide-and-conquer algorithm that splits the list into two halves, recursively converts each half into a BST, and then combines the two BSTs into one. Each of these steps takes O(n) time, and since the list is being repeatedly halved, there are log n levels of recursion.

**Space Complexity:**

The space complexity of this implementation is O(log n), where n is the number of nodes in the linked list. This is because of the space required for the recursion stack in the sortedListToBST function. Since the list is being repeatedly halved, there are log n levels of recursion, so the maximum depth of the recursion stack is log n. Each level of recursion requires a constant amount of space, so the total space complexity is O(log n).

**Note:** If the space used for the output BST is considered, the space complexity would be O(n), as a node in the BST is created for each node in the linked list.


# Binary Search Tree Operations

## 9. LeetCode _98_ Validate Binary Search Tree
Medium: Fundamental BST problem that requires understanding of tree traversal techniques.

https://leetcode.com/problems/validate-binary-search-tree/

### Solution 1: Recursive Range Check
```
bool isValidBSTHelper(struct TreeNode* root, long min, long max) {
    if (root == NULL) {
        return true;
    }

    if (root->val <= min || root->val >= max) {
        return false;
    }

    return isValidBSTHelper(root->left, min, root->val) && isValidBSTHelper(root->right, root->val, max);
}

bool isValidBST(struct TreeNode* root) {
    return isValidBSTHelper(root, LONG_MIN, LONG_MAX);
}
```

**Explanation:**

The selected code is a C implementation of a function to validate if a given binary tree is a Binary Search Tree (BST). It uses a helper function `isValidBSTHelper` to perform the validation.

The `isValidBSTHelper` function takes three parameters: a pointer to the root of the tree (or subtree), and two long integers `min` and `max` that represent the valid range of values for the root node.

The function first checks if the root is `NULL`. If it is, it means we've reached a leaf node, and we return `true` because a leaf node (**or an empty tree**) is a valid BST.

Next, it checks if the value of the root node is less than or equal to `min` or greater than or equal to `max`. If either of these conditions is `true`, it means the tree does not satisfy the BST property, so the function returns `false`.

If neither of the above conditions is `true`, the function recursively checks the left and right subtrees. For the left subtree, the function is called with `min` and `root->val` as the valid range of values. This is because all values in the left subtree must be less than the root's value. For the right subtree, the function is called with `root->val` and `max` as the valid range of values, because all values in the right subtree must be greater than the root's value. If both subtrees are valid BSTs, the function returns `true`. Otherwise, it returns `false`.

The `isValidBST` function is the main function that checks if a tree is a BST. It calls `isValidBSTHelper` with the root of the tree and the minimum and maximum values that a long can hold. This is done because **the value of the root of the BST can be any valid integer**, and using `LONG_MIN` and `LONG_MAX` ensures that any integer value will be valid for the root.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of the isValidBST function is O(n), where n is the number of nodes in the tree. This is because the function visits each node in the tree exactly once.

**Space Complexity:**

The space complexity of the function is O(h), where h is the height of the tree. This is due to the recursive nature of the function, which results in a call stack depth equal to the height of the tree in the worst case. In a balanced binary search tree, the height is log(n), so the space complexity would be O(log(n)). However, in the worst case scenario of a skewed tree, the height could be n, leading to a space complexity of O(n).

### Solution 2: In-order Traversal
```
bool inOrderTraversal(struct TreeNode* node, struct TreeNode** lastNode) {
    if (node == NULL) return true;
    
    // Traverse left subtree
    if (!inOrderTraversal(node->left, lastNode)) return false;
    
    // Check current node value with the last visited node value
    if (*lastNode != NULL && (*lastNode)->val >= node->val) return false;
    
    // Update last visited node
    *lastNode = node;

    // Traverse right subtree
    return inOrderTraversal(node->right, lastNode);
}

bool isValidBST(struct TreeNode* root) {
    struct TreeNode* lastNode = NULL;
    return inOrderTraversal(root, &lastNode);
}
```

**Explanation:**

The provided code is written in C and is used to validate if a given binary tree is a Binary Search Tree (BST). It does this by performing an in-order traversal of the tree and checking if the nodes are visited in ascending order, which is a property of BSTs.

The inOrderTraversal function takes two parameters: a pointer to the current node (node), and a double pointer to the last visited node (lastNode).

If the current node is NULL, the function returns true, as an empty tree is a valid BST.

Next, the function performs an in-order traversal of the left subtree. If the left subtree is not a valid BST (i.e., inOrderTraversal(node->left, lastNode) returns false), the function immediately returns false.

After visiting the left subtree, the function checks the value of the current node. If the last visited node is not NULL and its value is greater than or equal to the current node's value, the function returns false. This is because in a valid BST, the value of each node must be greater than the values of all nodes in its left subtree.

The function then updates the last visited node to the current node.

Finally, the function performs an in-order traversal of the right subtree. If the right subtree is not a valid BST, the function returns false. Otherwise, it returns true.

The isValidBST function is the main function that checks if a tree is a BST. It initializes the last visited node to NULL and calls inOrderTraversal with the root of the tree. If inOrderTraversal returns true, isValidBST also returns true, indicating that the tree is a valid BST. Otherwise, it returns false.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of this implementation is O(n), where n is the number of nodes in the tree. This is because the function visits each node in the tree exactly once during the in-order traversal.

**Space Complexity:**

The space complexity of the function is O(h), where h is the height of the tree. This is due to the recursive nature of the function, which results in a call stack depth equal to the height of the tree in the worst case. In a balanced binary search tree, the height is log(n), so the space complexity would be O(log(n)). However, in the worst case scenario of a skewed tree, the height could be n, leading to a space complexity of O(n).

### Edge Cases
1. Empty Tree:
    
    The function should return `true` for an empty tree, as an empty tree is considered a valid BST.

2. Single Node Tree: 
    
    A tree with a single node is also a valid BST. Your function should return true for this case.

3. All Nodes Have Same Value: 

    According to the problem statement, a valid BST requires that all nodes on the right of a node must have values strictly greater than the node's value, and all nodes on the left must have values strictly less than the node's value. Therefore, a tree where all nodes have the same value is not a valid BST. Your function should return false for this case.

4. Tree with Integer Boundary Values: 

    Your function should be able to handle trees where nodes have values at the boundaries of the integer range, i.e., INT_MIN and INT_MAX.

5. Skewed Tree: 

    A skewed tree (all the nodes are on one side of the root) is a valid BST if all the nodes follow the BST property. This case is also important to consider for analyzing the time and space complexity of your solution.

6. Tree with Non-Continuous Values: 

    A tree where the values of the nodes are not continuous, i.e., there are gaps between the values, is a valid BST if it follows the BST property. For example, a tree with nodes 1, 3, and 5 is a valid BST, but it might cause problems for some incorrect implementations.

## 10. LeetCode _230_ Kth Smallest Element in a BST
Medium: Requires in-depth knowledge of BST operations and can involve the use of augmentation or additional data structures like stacks.

https://leetcode.com/problems/kth-smallest-element-in-a-bst/

### Solution 1: In-order Traversal
```
void inorder(struct TreeNode* root, int k, int* counter, int* result) {
    if (root == NULL) {
        return;
    }
    inorder(root->left, k, counter, result);

    (*counter)++;
    if (*counter == k) {
        *result = root->val;
        return;
    }

    inorder(root->right, k, counter, result);
}

int kthSmallest(struct TreeNode* root, int k) {
    int counter = 0;
    int result = 0;
    inorder(root, k, &counter, &result);
    return result;
}
```

**Explanation:**

The code is written in C and is used to find the kth smallest element in a Binary Search Tree (BST). It does this by performing an in-order traversal of the tree, which visits the nodes in ascending order, and stops when it reaches the kth node.

The inorder function is a helper function that performs the in-order traversal. It takes four parameters: a pointer to the current node (root), the value of k, and pointers to two integers (counter and result).

If the current node is NULL, the function returns, as there are no nodes to visit.

The function first traverses the left subtree by calling inorder(root->left, k, counter, result). This is because in an in-order traversal, the left subtree is visited first.

Next, the function increments the counter. The counter keeps track of how many nodes have been visited so far.

If the counter is equal to k, the function updates result with the value of the current node and returns. This is because the current node is the kth node in the in-order traversal, and thus the kth smallest element in the BST.

If the counter is not equal to k, the function traverses the right subtree by calling inorder(root->right, k, counter, result).

The kthSmallest function is the main function that finds the kth smallest element in the BST. It initializes counter and result to 0, and calls inorder with the root of the tree. After inorder returns, result contains the kth smallest element, which is then returned by kthSmallest.

- inOrder function 

    The line of code void inorder(struct TreeNode* root, int k, int* counter, int* result) is the declaration of a function named inorder. This function is designed to perform an in-order traversal on a binary search tree (BST) and find the kth smallest element in it.

    The function takes four parameters:

    struct TreeNode* root: This is a pointer to the root node of the BST. The traversal starts from this node.

    int k: This is the position of the smallest element that we want to find in the BST. For example, if k is 1, we want to find the smallest element; if k is 2, we want to find the second smallest element, and so on.

    int* counter: This is a pointer to an integer that keeps track of the number of nodes that have been visited during the traversal. It's used to determine when we've reached the kth smallest element. When the number of visited nodes equals k, the current node's value is the kth smallest element in the BST.

    int* result: This is a pointer to an integer where the function will store the value of the kth smallest element once it's found.

    The function doesn't return a value; instead, it stores the result in the integer pointed to by result.

    The inorder function visits all nodes in the BST in in-order sequence (left subtree -> root -> right subtree). This sequence is always sorted in ascending order for a BST, so by counting the visited nodes, the function can find the kth smallest element.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of this implementation is O(n), where n is the number of nodes in the tree. This is because in the worst-case scenario, the function may need to visit all the nodes in the tree (when k equals the total number of nodes).

**Space Complexity:**

The space complexity of this implementation is O(h), where h is the height of the tree. This is due to the recursive nature of the function, which results in a call stack depth equal to the height of the tree in the worst case. In a balanced binary search tree, the height is log(n), so the space complexity would be O(log(n)). However, in the worst case scenario of a skewed tree, the height could be n, leading to a space complexity of O(n).

### Solution 2: Iterative In-order Traversal
```
int kthSmallest(struct TreeNode* root, int k) {
    struct TreeNode* stack[1000];  // Assume the tree has at most 1000 nodes
    int top = -1;

    while (true) {
        while (root != NULL) {
            stack[++top] = root;
            root = root->left;
        }
        root = stack[top--];
        if (--k == 0) {
            return root->val;
        }
        root = root->right;
    }
}
```

**Explanation:**

The provided code is a C implementation of a function to find the kth smallest element in a Binary Search Tree (BST). It does this by performing an iterative in-order traversal of the tree, which visits the nodes in ascending order, and stops when it reaches the kth node.

The kthSmallest function takes two parameters: a pointer to the root of the tree (root), and the value of k.

The function uses a stack to keep track of the nodes to visit. The stack is an array of pointers to TreeNode structures, and top is an index that points to the top of the stack. The stack is initialized to be able to hold up to 1000 nodes, and top is initialized to -1, indicating that the stack is empty.

The outer while (true) loop continues until the function returns. Inside this loop, the function first pushes all the nodes from the root to the leftmost node onto the stack. This is done by the inner while (root != NULL) loop, which pushes the current node onto the stack and then moves to the left child.

After all the nodes from the root to the leftmost node have been pushed onto the stack, the function pops a node from the stack, decreases k by 1, and checks if k is 0. If k is 0, the function returns the value of the current node, because the current node is the kth smallest element in the BST.

If k is not 0, the function moves to the right child of the current node. The next iteration of the outer loop will then push all the nodes from the right child to its leftmost descendant onto the stack.

This process continues until the kth smallest element is found and returned. If the tree has less than k nodes, the function will eventually try to pop a node from an empty stack, which is not handled in the code. In a complete implementation, you would need to add error checking code to handle this case.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of this solution is O(h + k), where h is the height of the tree and k is the input to the function. Here's why:

1. The first while loop inside the main loop is responsible for traversing to the leftmost node of the current subtree. This operation takes O(h) time in the worst case, where h is the height of the tree. This is because in a binary search tree, the leftmost node is the smallest and is reached by traversing h levels down the tree.

2. After reaching the leftmost node, the algorithm pops elements from the stack and checks if the current element is the kth smallest element. In the worst case, this operation can take O(k) time as it might have to pop k elements from the stack.
So, the total time complexity is O(h + k).

**Space Complexity:**

The space complexity of this solution is O(h), where h is the height of the tree. This is because in the worst-case scenario, the stack will contain all the nodes along the path from the root to the leftmost node, which is the height of the tree. Even when the algorithm pops elements from the stack, it might have to push the right children of the popped nodes onto the stack. However, because we're dealing with a binary search tree, the right child would not have a left child, so the height of the stack (which represents the depth of recursion or the height of the tree) would not increase. Therefore, the space complexity remains O(h).

### Edge Cases
1. Empty Tree: 

    If the tree is empty (i.e., the root is NULL), the function should handle this case gracefully. In the provided code, if the tree is empty, the function will eventually try to pop a node from an empty stack, which is not handled in the code. In a complete implementation, you would need to add error checking code to handle this case.

2. k is larger than the number of nodes in the tree: 

    If k is larger than the number of nodes in the tree, the function should return an appropriate value or error message. In the provided code, if k is larger than the number of nodes, the function will eventually try to pop a node from an empty stack, which is not handled in the code.

3. k is less than 1: 
    
    If k is less than 1, the function should return an appropriate value or error message, as it doesn't make sense to find the 0th or negative kth smallest element.

4. Tree with duplicate values: 
    
    If the tree contains duplicate values, the function should still work correctly. The in-order traversal of a BST visits the nodes in non-decreasing order, so the kth smallest element is the kth element in the in-order traversal, even if there are duplicate values.

5. Tree with only one node: 

    If the tree has only one node, the function should still return the correct result. If k is 1, the function should return the value of the root. If k is not 1, the function should return an appropriate value or error message.

countNodes function is needed to avoid edge case where k is larger than the number of nodes in the tree.

```
int countNodes(struct TreeNode* root) {
    if (root == NULL) {
        return 0;
    }
    return 1 + countNodes(root->left) + countNodes(root->right);
}
```

### Follow-up Questions
1. What is the time complexity of the in-order traversal solution for finding the kth smallest element in a BST?

    The time complexity of the in-order traversal solution for finding the kth smallest element in a Binary Search Tree (BST) is O(h + k), where h is the height of the tree and k is the position of the kth smallest element.

2. If the BST is modified often (i.e., we can do insert and delete operations) and you need to find the kth smallest frequently, how would you optimize?

    If the BST is modified often and we need to find the kth smallest element frequently, we can optimize the operations by augmenting the tree with an additional field in each node: the size of the subtree rooted at that node. This size field will store the number of nodes in the subtree rooted at the node, including the node itself.

    ```
    struct TreeNode {
    int val;
    int size;  // The size of the subtree rooted at this node
    struct TreeNode* left;
    struct TreeNode* right;
    };
    ```
    When we insert or delete a node, we update the size fields of the affected nodes. This takes O(h) time, where h is the height of the tree.


# Merge Operations and External Sorting
## 11. LeetCode _2181_ Merge Nodes in Between Zeros
Medium: While conceptually straightforward, requires careful traversal and manipulation of linked list nodes.

https://leetcode.com/problems/merge-nodes-in-between-zeros/


### Solution 1: Two Pointers
```
struct ListNode* mergeNodes(struct ListNode* head) {
    if (head == NULL) return NULL;

    struct ListNode temp;
    struct ListNode* tail = &temp;
    tail->next = NULL;
    
    struct ListNode* start = head->next;
    struct ListNode* end = start;
    int sum = 0;
    while (end != NULL) {
        if (end->val != 0) {
            sum += end->val;
        } else if (sum > 0) {
            struct ListNode* newNode = (struct ListNode*)malloc(sizeof(struct ListNode));
            newNode->val = sum;
            newNode->next = NULL;
            tail->next = newNode;
            tail = newNode;
            sum = 0;
        }
        end = end->next;
    }

    return temp.next;
}
```

**Explanation:**

The function mergeNodes takes a linked list as input and returns a new linked list where sequences of non-zero nodes in the input list are merged into single nodes in the output list. The value of each merged node is the sum of the values of the original nodes.

The function starts by checking if the input list is empty. If it is, the function returns NULL.

Next, the function creates a temporary node temp and a pointer tail that points to temp. This temporary node is used to avoid special case handling for the head of the result list. The tail pointer is used to add new nodes to the end of the list.

The function then creates two pointers, start and end, that both point to the second node in the input list (the first node after the initial zero). The start pointer is used to keep track of the start of the current sequence of non-zero nodes, and the end pointer is used to iterate through the list.

The function also initializes a variable sum to 0. This variable is used to accumulate the values of the nodes in the current sequence of non-zero nodes.

The function then enters a while loop that continues until end is NULL, i.e., until the end of the list is reached. Inside the loop, if the value of the current node is not zero, it is added to sum. If the value of the current node is zero and sum is greater than zero, a new node is created with sum as its value, and this new node is added to the end of the list. The tail pointer is then moved to the new node, and sum is reset to 0 for the next sequence of non-zero nodes.

Finally, after the loop, the function returns the head of the newly formed list, which is the node after temp.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of this function is O(n), where n is the number of nodes in the input list. This is because the function processes each node exactly once in the while loop.

**Space Complexity:**

The space complexity of this function is indeed O(1), which means it uses constant space.The function only uses a fixed amount of space to store the temporary node, the tail node pointer, the start and end node pointers, and the sum, regardless of the size of the input list. The new nodes that are created in the function are part of the output, so they do not contribute to the space complexity.

### Solution 2
```
// Solution 2
struct ListNode* mergeNodes(struct ListNode* head) {

    if (head == NULL) {
        return NULL;
    }

    struct ListNode temp;
    struct ListNode* current = &temp;
    int sum = 0;

    while (head != NULL) {
        if (head->val != 0) {
            sum += head->val;
        } else {
            if (sum != 0) {
                struct ListNode* newNode = (struct ListNode*)malloc(sizeof(struct ListNode));
                newNode->val = sum;
                newNode->next = NULL;
                current->next = newNode;
                current = newNode;
                sum = 0;
            }
        }
        head = head->next;
    }

    return temp.next;    
}
```
**Explanation:**

The provided C code is a function named mergeNodes that takes a linked list and merges all nodes between two zero nodes (or a zero node and the end of the list) into a single node. The value of the new node is the sum of all the values of the nodes that were merged. If the list starts with non-zero nodes, those nodes are also merged and added to the beginning of the new list.

The function takes as input a pointer to the head of the linked list. If the head is NULL, meaning the list is empty, the function returns NULL.

A temporary node temp is created to serve as the dummy head of the new list. A pointer current is initialized to point to temp. This pointer will always point to the last node in the new list. An integer sum is initialized to 0 to keep track of the sum of the values of the nodes to be merged.

The function then enters a loop that continues until it has visited all nodes in the input list. Inside the loop, if the value of the current node is not zero, it adds the value to sum. If the value is zero, it checks if sum is not zero. If sum is not zero, it creates a new node, sets its value to sum, sets its next pointer to NULL, adds it to the end of the new list, and updates current to point to the new node. It then resets sum to zero.

After visiting a node, the function moves to the next node in the input list. When all nodes have been visited, the function returns the first node in the new list, which is the node following temp.

This function does not handle the case where the input list ends with one or more non-zero nodes. In a complete implementation, you would need to add code to handle this case after the loop.


**Complexity Analysis:**

**Time Complexity:**

The time complexity of this function is O(n), where n is the number of nodes in the input list. This is because the function processes each node exactly once in the while loop.

**Space Complexity:**

The space complexity of this function is O(m), where m is the number of groups of non-zero nodes in the input list. In the worst case, where there are no zero nodes, m would be equal to 1, and the space complexity would be O(1). In the best case, where every node is a zero node, m would be 0, and the space complexity would also be O(1). In the average case, m would be less than n, so the space complexity would be less than O(n).

The space complexity is due to the new list that the function creates. Each group of non-zero nodes in the input list results in one node in the new list. The function uses a constant amount of space to store the temporary node, the current node pointer, and the sum, so these do not contribute to the space complexity.


### Edge Cases

1. Empty List:
    - Input: []
    - Expected Output: []
    - Explanation: No nodes to process; should return an empty list.

2. Single Zero:
    - Input: [0]
    - Expected Output: []
    - Explanation: Only a single zero with no numbers in between, so no sums to report.

3. Two Zeros, No Intervening Nodes:
    - Input: [0, 0]
    - Expected Output: [0]
    - Explanation: No numbers between zeros means the sum is 0, but no node for the sum should be created.

4. Multiple Zeros, No Intervening Nodes:
    - Input: [0, 0, 0]
    - Expected Output: [0, 0]
    - Explanation: Each pair of zeros results in a new node, even if the sum is zero.

5. Numbers Only Between First and Last Zero:
    -   Input: [0, 1, 3, 5, 0]
    - Expected Output: [9]
    - Explanation: All values between the first and last zeros should be summed up.

6. Numbers and Zeros Interspersed:
    - Input: [0, 1, 0, 3, 5, 0, 4, 0, 0, 2, 0]
    - Expected Output: [1, 8, 4, 0, 2]
    - Explanation: This tests that the function correctly resets the sum after each zero and handles consecutive zeros correctly.

7. All Nodes Are Non-Zero Between Zeros:
    - Input: [0, 1, 2, 3, 0]
    - Expected Output: [6]
    - Explanation: All non-zero nodes between the start and end zeros should be summed.

8. Ending Without a Zero:
    - Input: [0, 1, 2, 3]
    - Expected Output: []
    - Explanation: If the list does not end with a zero, it might signify incomplete data. Handling depends on the problem's specifications, but typically you would expect it to end with zero.

7. Zeros at the End:
    - Input: [0, 1, 2, 0, 0, 0]
    - Expected Output: [3, 0, 0]
    - Explanation: The sequence should handle multiple ending zeros correctly, each leading to a zero value node

## 12. LeetCode _23_ Merge k Sorted Lists
Hard: Complexity arises from managing multiple sorted structures; typically solved using a priority queue or divide-and-conquer approach with merging of lists.

https://leetcode.com/problems/merge-k-sorted-lists/

### Solution 1: Sequential merge - brute force
```
struct ListNode* mergeTwoLists(struct ListNode* l1, struct ListNode* l2) {
    struct ListNode temp;
    struct ListNode* current = &temp;

    while (l1 != NULL && l2 != NULL) {
        if (l1->val < l2->val) {
            current->next = l1;
            l1 = l1->next;
        } else {
            current->next = l2;
            l2 = l2->next;
        }
        current = current->next;
    }

    if (l1 != NULL) {
        current->next = l1;
    } else {
        current->next = l2;
    }

    return temp.next;
}

struct ListNode* mergeKLists(struct ListNode** lists, int listsSize) {
    if (listsSize == 0) {
        return NULL;
    }

    struct ListNode* result = lists[0];
    for (int i = 1; i < listsSize; i++) {
        result = mergeTwoLists(result, lists[i]);
    }

    return result;
}
```

**Explanation:**

The provided code is a solution for merging k sorted linked lists into one sorted linked list. It consists of two functions: mergeTwoLists and mergeKLists.

The mergeTwoLists function takes two sorted linked lists (l1 and l2) as input and merges them into one sorted linked list. It starts by creating a temporary node temp and a pointer current that points to temp. The current pointer is used to keep track of the last node in the merged list.

The function then enters a while loop that continues until either l1 or l2 is NULL. Inside the loop, the function compares the values of the current nodes of l1 and l2. If the value of l1's current node is less than the value of l2's current node, the function adds l1's current node to the merged list and moves l1 to its next node. Otherwise, the function adds l2's current node to the merged list and moves l2 to its next node. After adding a node to the merged list, the function moves current to the newly added node.

After the loop, the function checks if l1 or l2 still has nodes left. If l1 is not NULL, the function adds the remaining nodes of l1 to the merged list. If l2 is not NULL, the function adds the remaining nodes of l2 to the merged list.

Finally, the function returns the node after temp, which is the head of the merged list.

The mergeKLists function takes an array of sorted linked lists (lists) and the size of the array (listsSize) as input and merges all the lists into one sorted list. If listsSize is 0, the function returns NULL. Otherwise, the function initializes result to the first list in lists and then enters a for loop that starts from the second list in lists. Inside the loop, the function merges result and the current list in lists using mergeTwoLists and assigns the merged list back to result.

After the loop, the function returns result, which is the head of the merged list of all the lists in lists.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of this implementation is O(kN), where k is the number of linked lists and N is the total number of nodes across all lists. This is because in the worst-case scenario, we are comparing the smallest node from each list with the smallest node from all other lists, which results in kN comparisons.

**Space Complexity:**

The space complexity is O(1), as we are not using any additional space that scales with the input size. We are only using a constant amount of space to store the temporary node and pointers in the mergeTwoLists function. The new nodes created in the merged list do not count towards the space complexity as they are part of the desired output.


### Solution 2: Priority Queue
```
struct HeapNode {
    int val;
    struct ListNode *node;
};

void swap(struct HeapNode **x, struct HeapNode **y) {
    struct HeapNode* temp = *x;
    *x = *y;
    *y = temp;
}

void heapify(struct HeapNode **heap, int i, int size) {
    int smallest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < size && heap[left]->val < heap[smallest]->val) {
        smallest = left;
    }
    if (right < size && heap[right]->val < heap[smallest]->val) {
        smallest = right;
    }
    if (smallest != i) {
        swap(&heap[i], &heap[smallest]);
        heapify(heap, smallest, size);
    }
}

struct ListNode* mergeKLists(struct ListNode** lists, int listsSize) {
    if (listsSize == 0) return NULL;

    // Initialize a min heap
    struct HeapNode** heap = (struct HeapNode**)malloc(listsSize * sizeof(struct HeapNode*));
    int heapSize = 0;
    for (int i = 0; i < listsSize; i++) {
        if (lists[i] != NULL) {
            struct HeapNode* hNode = (struct HeapNode*)malloc(sizeof(struct HeapNode));
            hNode->val = lists[i]->val;
            hNode->node = lists[i];
            heap[heapSize++] = hNode;
        }
    }

    // Build the heap
    for (int i = (heapSize - 1) / 2; i >= 0; i--) {
        heapify(heap, i, heapSize);
    }

    struct ListNode* head = NULL, *tail = NULL;

    // Process the heap
    while (heapSize > 0) {
        struct HeapNode* root = heap[0];
        if (!head) {
            head = tail = root->node;
        } else {
            tail->next = root->node;
            tail = tail->next;
        }

        // Move to the next node of the extracted list
        if (root->node->next) {
            root->node = root->node->next;
            root->val = root->node->val;
        } else {
            // Replace root with last element and reduce heap size
            heap[0] = heap[heapSize - 1];
            heapSize--;
        }

        // Heapify the root again
        heapify(heap, 0, heapSize);
    }

    free(heap);
    return head;
}
```

**Explanation:**

The provided code is a solution for merging k sorted linked lists into one sorted linked list using a priority queue (implemented as a min-heap). The code consists of a HeapNode struct, a swap function, a heapify function, and a mergeKLists function.

The HeapNode struct is used to store a value and a pointer to a node in a linked list. The value is used as the key for the min-heap.

The swap function is a helper function that swaps two HeapNode pointers. It's used in the heapify function to swap nodes in the heap.

The heapify function is used to maintain the heap property of the min-heap. It takes a heap, an index i, and the size of the heap as input. The function ensures that the subtree rooted at index i is a min-heap. If the node at index i is not the smallest among its children, the function swaps it with its smallest child and recursively heapifies the affected subtree.

The mergeKLists function takes an array of sorted linked lists (lists) and the size of the array (listsSize) as input and merges all the lists into one sorted list. If listsSize is 0, the function returns NULL. Otherwise, the function initializes a min-heap with the first node from each list. The function then enters a while loop that continues until the heap is empty. Inside the loop, the function extracts the root of the heap (which is the smallest node), adds it to the merged list, and replaces it with the next node from the same list. If the list is exhausted, the function replaces the root with the last node in the heap and reduces the heap size. After replacing the root, the function heapifies the root to maintain the heap property.

Finally, the function frees the heap and returns the head of the merged list.

**Complexity Analysis:**

**Time Complexity:**

The time complexity of this priority queue implementation is O(N log K), where N is the total number of nodes across all linked lists and K is the number of linked lists. This is because each insertion into and deletion from a binary heap takes log K time and we do this for all N nodes.

**Space Complexity:**

The space complexity is O(K), where K is the number of linked lists. This is because at any point in time, the maximum size of the priority queue (heap) is K (it holds at most one node from each of the K lists).

### Edge Cases

1. Empty List of Lists: 
    
    The input array lists is empty, i.e., listsSize == 0. Your function should return NULL in this case, as there are no lists to merge.

2. Lists Containing NULLs: 

    Some or all of the lists in the lists array could be NULL. Your function should effectively skip over these NULL lists and still merge the non-NULL lists correctly.

3. Single List: 

    The lists array contains only one list. The function should simply return that list as there is nothing to merge it with.

4. Lists of Varying Lengths: 

    The lists within the lists array might have significantly different lengths. Your implementation should be efficient even when the size disparity between lists is large.

5. All Elements the Same: 

    All the lists might contain the same elements or the resulting merged list might have repeated elements. Ensure that your solution can handle duplicates properly.

6. Large Values or Lists: 

    The lists might contain very large values or might be very long. It’s important to ensure that the solution efficiently handles large data without performance degradation.

7. Single Element Lists: 

    Some lists might contain only one element. These should be merged correctly with other single-element lists or longer lists.