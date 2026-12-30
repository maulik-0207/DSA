# 1. Arrays, Strings & Matrix

Fill this in with your own words. Copy this page into the next topic's folder and change the questions.

## Notes

### Big O:

- **Asympotic Notations:** Asymptotic notations are mathematical tools used to describe the growth rate of an algorithm’s time or space complexity as the input size becomes very large. They help compare the efficiency of algorithms independent of machine or language.
- Big-O gives the worst-case time complexity of an algorithm.
- O(1) - Constant Time: 
    - Execution time remains approximately the same regardless of input size.
        ```python
        numbers = [10, 20, 30, 40, 50]
        print(numbers[0])
        ```
    - Even if the list contains 1 million elements, accessing the first element takes constant time.
- O(log n) - Logarithmic Time:
    - Imagine you have a sorted list of 1,000 numbers and want to find one number.
    - Instead of checking every element, you repeatedly divide the search area by 2.
    - Ex. Binary Search
    - The important thing: You are NOT processing all 1,000 elements.
- O(n) - Linear Time:
    - Execution time grows proportionally to input size.
    - Ex. Printing each number from list.
- O(n log n) - Linearithmic Time:
    - Now imagine you have 1,000 numbers and want to sort them.
    - You divide the list into smaller lists, sort those lists, and combine them.
    - Ex. Merge Sort
    - There are approximately log n levels of division.
    - At each level, all n elements are processed during merging.
    - Therefore: n × log n.
- O(n²) - Quadratic Time:
    - Execution time grows proportionally to the square of input size.
    - Usually occurs with nested loops.
    - Ex. Bubble/Selection Sort

### Arrays

- How arrays sit in memory:
    - An array stores elements in contiguous memory locations.
    - Contiguous means all elements are stored next to each other in memory.
    - Imagine an array: numbers = [10, 20, 30, 40, 50]
    - If each element occupies 4 bytes: Starting memory adress is 1000.
        | Index | Value | Address |
        | --- | --- | --- |
        | 0 | 10  | 1000 |
        | 1 | 20  | 1004 |
        | 2 | 30  | 1008 |
        | 3 | 40  | 1012 |
        | 4 | 50  | 1016 |
    - The address of an element can be calculated directly:
        `Address = BaseAddress + (Index X ElementSize)`
    - That's why accessing an array element by index takes O(1) time.

- Why Inserting at the Front Is Slow
    - Suppose we have this array: `numbers = [10, 20, 30, 40, 50]`
    - Now we want to insert 5 at index 0.
    - The resulting array: [5, 10, 20, 30, 40, 50]
    - But Computer must shift the existing elements to the right.
        | Element |Before Insertion | After Insertion |
        | --- | --- | --- |
        | 5 | Not Present | Index 0 |
        | 10 | Index 0 | Index 1 |
        | 20 | Index 1 | Index 2 |
        | 30 | Index 2 | Index 3 | 
        | 40 | Index 3 | Index 4 |
        | 50 | Index 4 | Index 5 |
    - For an array containing:
        - 5 elements → shift 5 elements.
        - 10,000 elements → shift 10,000 elements.
    - Therefore, inserting at the beginning requires O(n) time.


### Changing an Array In Place

- In-place modification means changing an existing array/list directly without creating another array to store the result.
- We modify the original list directly.
- Space complexity: O(1) auxiliary space.
- Two Pointers Technique

### Prefix Sums

- Prefix Sum is a technique used to calculate the sum of a range of array elements efficiently.
- Imagine you have: numbers = [2, 4, 6, 8, 10]
- You want to calculate the sum of elements between different indexes.
- For example:
    - Index 0 to 2 = 2 + 4 + 6 = 12
    - Index 1 to 3 = 4 + 6 + 8 = 18
    - Index 2 to 4 = 6 + 8 + 10 = 24
- Calculating these sums repeatedly can be expensive. Prefix sums solve this problem.
- A prefix sum stores the cumulative sum of elements in new array or by replacing elements of existing array.
    - Original array: [2, 4, 6, 8, 10]
    - Prefix Sum array: [2, 6, 12, 20, 30]
- `RangeSum(L,R) = Prefix[R] - Prefix[L-1]`
- `RangeSum(1,3) = Prefix[3] - Prefix[0] = 20 - 2 = 18`



## Mistakes to remember

- get() and set() allow negative indexes, so put one more condition of `index < 0`
- If intial capacity set to 0 then it never resized, so handle it during resizing by `self.size = max(1, self.size * 2)`


- `self._matrix = [[0] * cols] * rows`: * rows duplicates references to the same inner list, not independent inner lists.
- Although it looks correct, internally both rows reference the same list.

## Resources

- Rotate 90 degree in place: https://www.youtube.com/watch?v=Z0R2u6gd3GU