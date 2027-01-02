# 2. Recursion

Fill this in with your own words. Copy this page into the next topic's folder and change the questions.

## Notes

- In recursion, a function calls itself to solve a problem by breaking it into smaller subproblems.
- There are two important parts:
    1. Base Case
        - The condition that stops recursion.
        - It prevents the function from calling itself forever.
        - It gives the final result directly.
    2. Recursive Case
        - The part where a function calls itself.
        - It reduces the problem into a smaller problem.
        - It moves towards the base case. 

- A call stack is a data structure that keeps track of function calls in a program.
- It follows the LIFO (Last In, First Out) principle.
- A stack overflow happens when the call stack runs out of available memory.

### Counting the calls to find Time Complexity

- When analysing recursion, we can find time complexity by counting how many times a function is called.
- The main idea is:
    1. Count the total number of function calls.
    2. Identify how the input size changes.
    3. Express the number of calls using Big-O notation.
- Example: Linear Recursion — O(n)
    ```python
    def count(n):
        if n == 0:       # Base case
            return

        print(n)
        count(n - 1)     # Recursive case

    count(5)
    ```
    - Counting function calls

    | Function call | What happens |
    | --- | --- |
    | count(5)	| Recursive call |
    | count(4)	| Recursive call |
    | count(3)	| Recursive call |
    | count(2)	| Recursive call |
    | count(1)	| Recursive call |
    | count(0)	| Base case |

    - Total calls = 6.
    - For input n, the number of calls is: T(n)=n+1
    - Therefore: O(n)
- Example: Binary Search — O(log n)
    - Binary search divides the search space into half in every recursive call.
    - For n = 16, Total calls = 5.
    - T(n)=log_2(n)+1

- When a recursive function calls itself repeatedly, Python limits how deep the recursion can go.

- This limit helps prevent excessive recursion from consuming too many resources.
- Python has a default recursion limit that is commonly around 1000 calls.

```python
import sys
print(sys.getrecursionlimit())
sys.setrecursionlimit(2000)
```


## Mistakes to remember


## Resources

