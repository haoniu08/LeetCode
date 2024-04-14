# CS 5008 Mock Interview

**Contents**
1. [Array Manipulation and Two Pointers](#array-manipulation-and-two-pointers)
    1. [LeetCode _53_ Maximum Subarray](#1-leetcode-53-maximum-subarray)
    2. [LeetCode _11_ Container with the Most Water](#2-leetcode-11-container-with-the-most-water)
    3. [LeetCode _1338_ Reduce Array Size to Half](#3-leetcode-1338-reduce-array-size-to-half)
    4. [LeetCode _912_ Sort an Array](#4-leetcode-912-sort-an-array)

2. [Linked List Manipulations](#linked-list-manipulations)
    1. [LeetCode _147_ Insertion Sort List](#5-leetcode-147-insertion-sort-list)
    2. [LeetCode _82_ Remove Duplicates from Sorted List II](#6-leetcode-82-remove-duplicates-from-sorted-list-ii)
    3. [LeetCode _148_ Sort List](#7-leetcode-148-sort-list)
    4. [LeetCode _109_ Convert Sorted List to Binary Search Tree](#8-leetcode-109-convert-sorted-list-to-binary-search-tree)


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

https://leetcode.com/problems/reduce-array-size-to-the-half/description/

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

The function minSetSize takes an array and its size as input. It returns the minimum number of unique elements that need to be removed to achieve the goal.

The function compare is a comparator function used by the qsort function to sort an array in descending order. It takes two generic pointers as arguments, casts them to integer pointers, and subtracts the value pointed to by a from the value pointed to by b.

In minSetSize, the first loop finds the maximum value in the array. This is used to create a frequency array freq of size maxVal + 1, where freq[i] is the number of occurrences of i in the array.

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
    struct ListNode* current = head;

    while (current) {
        while (current->next && current->val == current->next->val) {
            current = current->next;
        }

        if (prev->next == current) {
            prev = current;
        } else {
            prev->next = current->next;
        }

        current = current->next;
    }

    return temp->next;
}
```

**Explanation:**

The function `deleteDuplicates` removes all duplicates from a sorted linked list. 

It takes a pointer to the head of the list as an argument. If the list is empty or contains only one node, the function simply returns the head of the list, as there are no duplicates to remove.

If the list contains more than one node, the function creates a temporary node `temp` and sets its `next` pointer to the head of the list. The `current` and `prev` pointers are initialized to point to the head of the list and `temp`, respectively.

The function then enters a loop that continues until `current` becomes `NULL`. Inside the loop, if `current` and its next node have the same value (indicating a duplicate), `current` is moved forward until it points to the last node of the duplicates.

Then, the function checks if `prev->next` is equal to `current`. If they are equal, it means that `current` did not move in the inner while loop, indicating that `current` is not a duplicate. In this case, `prev` is moved forward to `current`.

If `prev->next` is not equal to `current`, it means that `current` moved in the inner while loop, indicating that `current` is a duplicate. In this case, `prev->next` is set to `current->next`, effectively skipping over the duplicates and removing them from the list.

Finally, `current` is moved forward to `current->next`, and the loop continues until `current` becomes `NULL`.

After the loop ends, the function returns `temp->next`, which is the head of the list with all duplicates removed.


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

## 10. LeetCode _230_ Kth Smallest Element in a BST
Medium: Requires in-depth knowledge of BST operations and can involve the use of augmentation or additional data structures like stacks.

https://leetcode.com/problems/kth-smallest-element-in-a-bst/

# Merge Operations and External Sorting
## 11. LeetCode _2181_ Merge Nodes in Between Zeros
Medium: While conceptually straightforward, requires careful traversal and manipulation of linked list nodes.

https://leetcode.com/problems/merge-nodes-in-between-zeros/

## 12. LeetCode _23_ Merge k Sorted Lists
Hard: Complexity arises from managing multiple sorted structures; typically solved using a priority queue or divide-and-conquer approach with merging of lists.

https://leetcode.com/problems/merge-k-sorted-lists/