# DSA Together

One roadmap, followed with a friend. Each person keeps their own copy and uses their own language. The tasks and the 11 PM deadline are the same for both.

- This week's tasks and my points: [scoreboard.md](scoreboard.md)
- Notes for the current topic: [01_arrays/README.md](01_arrays/README.md)

## Every topic, in this order

1. **Learn** the ideas from one video or article. Do this on the same day as the first Implement task.
2. **Implement** each item from scratch, one a day, without looking. Run it on a normal case, an empty case and a single-item case.
3. **LeetCode**: solve the listed problems in order, one a day. Start only after the Implement list is done.

Keep the code and notes for a topic in one folder, such as `01_arrays/`.

## Every day

1. Do today's task from the scoreboard.
2. Add a line or two to the topic's notes.
3. Send each other a screenshot before 11 PM.
4. Fill in your points.

Stuck for 30 minutes? Read the solution, close it, and write the code yourself. That still counts as done. Try the same one again on Sunday.

## Every Sunday

1. Redo one thing from this week from memory. This is Sunday's task.
2. Total your points and compare with your friend.
3. Copy the next six tasks from the roadmap into both scoreboards.

## Points

| What | Points |
| --- | --- |
| Today's task done, screenshot sent before 11 PM | +5 |
| Today's task missed | -5 |
| Extra easy problem | +1 |
| Extra medium problem, or an optional Implement item | +2 |
| Extra hard problem | +4 |

- Extras count only after today's task is done, only if you solved them yourself, and at most 3 a day.
- Extras come from the current topic or one already finished.
- Each person gets 2 freeze days a month. Tell the other person beforehand. A freeze day scores 0 and keeps the streak.
- The streak is shared. It grows only on days when both of you finish.
- Every four weeks, the person with fewer points throws the party. Then points go back to 0.

## Roadmap

19 topics, 63 things to implement and 107 LeetCode problems.

| # | Topic | Implement | LeetCode |
| --- | --- | --- | --- |
| 1 | Arrays, Strings & Matrix | 4 | 8 |
| 2 | Recursion | 3 | 3 |
| 3 | Sorting | 5 | 5 |
| 4 | Hashing | 2 | 6 |
| 5 | Two Pointers | 2 | 6 |
| 6 | Sliding Window | 1 | 5 |
| 7 | Searching | 2 | 6 |
| 8 | Linked Lists | 4 | 7 |
| 9 | Stacks & Queues | 5 | 6 |
| 10 | Trees & BST | 5 | 9 |
| 11 | Heaps | 3 | 5 |
| 12 | Backtracking | 2 | 5 |
| 13 | Graphs 1: Traversal | 5 | 7 |
| 14 | Graphs 2: Shortest Path & MST | 6 | 5 |
| 15 | Greedy & Intervals | 2 | 6 |
| 16 | Dynamic Programming | 6 | 9 |
| 17 | Tries | 1 | 2 |
| 18 | Bits & Math | 2 | 4 |
| 19 | Advanced: String Matching & Range Queries | 3 | 3 |

### 1. Arrays, Strings & Matrix

**Step 1: Learn**

- Big-O: O(1), O(log n), O(n), O(n log n), O(n²)
- How arrays sit in memory, and why inserting at the front is slow
- Changing an array in place, prefix sums
- Python / Java: `list` / `ArrayList`, `StringBuilder`

**Step 2: Implement**

- [ ] Dynamic array, part 1: append, get, set, resize by doubling
- [ ] Dynamic array, part 2: insert, delete, reverse
- [ ] Matrix: transpose, rotate 90°, spiral order
- [ ] Strings without built-ins: reverse, palindrome check, anagram check
- [ ] Prefix sum array: sum of any range in O(1) (optional)

**Step 3: LeetCode**

- [ ] [1929. Concatenation of Array](https://leetcode.com/problems/concatenation-of-array/) · Easy
- [ ] [1480. Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/) · Easy
- [ ] [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/) · Easy
- [ ] [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) · Easy
- [ ] [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) · Medium
- [ ] [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) · Medium
- [ ] [48. Rotate Image](https://leetcode.com/problems/rotate-image/) · Medium
- [ ] [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) · Medium

Extras for bonus points:

- [ ] [485. Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/) · Easy
- [ ] [189. Rotate Array](https://leetcode.com/problems/rotate-array/) · Medium
- [ ] [41. First Missing Positive](https://leetcode.com/problems/first-missing-positive/) · Hard

### 2. Recursion

**Step 1: Learn**

- Base case and recursive case
- The call stack, and what a stack overflow is
- Counting the calls to find the time complexity
- Python / Java: Recursion limit about 1000 / `StackOverflowError`

**Step 2: Implement**

- [ ] Factorial, sum of digits, Fibonacci
- [ ] Reverse an array and check a palindrome, without loops
- [ ] Fast power: xⁿ in O(log n)

**Step 3: LeetCode**

- [ ] [509. Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) · Easy
- [ ] [231. Power of Two](https://leetcode.com/problems/power-of-two/) · Easy
- [ ] [50. Pow(x, n)](https://leetcode.com/problems/powx-n/) · Medium

Extras for bonus points:

- [ ] [779. K-th Symbol in Grammar](https://leetcode.com/problems/k-th-symbol-in-grammar/) · Medium

### 3. Sorting

**Step 1: Learn**

- Stable vs unstable, in place vs extra memory
- Best, average and worst case of each sort
- Why comparison sorting cannot beat O(n log n)
- Python / Java: `sorted(key=...)` / `Arrays.sort`, `Comparator`

**Step 2: Implement**

- [ ] Bubble sort with early stop, and selection sort: O(n²)
- [ ] Insertion sort: O(n²), fast on nearly sorted input
- [ ] Merge sort: O(n log n), stable, needs O(n) extra memory
- [ ] Quick sort with a random pivot: O(n log n) average, O(n²) worst
- [ ] Counting sort: O(n + k), for small whole numbers
- [ ] Radix sort: digit by digit, using counting sort (optional)

**Step 3: LeetCode**

- [ ] [88. Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) · Easy
- [ ] [912. Sort an Array](https://leetcode.com/problems/sort-an-array/) · Medium
- [ ] [75. Sort Colors](https://leetcode.com/problems/sort-colors/) · Medium
- [ ] [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/) · Medium
- [ ] [179. Largest Number](https://leetcode.com/problems/largest-number/) · Medium

Extras for bonus points:

- [ ] [1122. Relative Sort Array](https://leetcode.com/problems/relative-sort-array/) · Easy
- [ ] [493. Reverse Pairs](https://leetcode.com/problems/reverse-pairs/) · Hard

### 4. Hashing

**Step 1: Learn**

- Hash functions, collisions, load factor
- Why lookup is O(1) on average but O(n) at worst
- Counting frequencies, remembering what you have seen
- Python / Java: `dict`, `set` / `HashMap`, `HashSet`

**Step 2: Implement**

- [ ] Hash map with chaining: put, get, remove, resize
- [ ] Hash set
- [ ] Hash map with open addressing (linear probing) (optional)

**Step 3: LeetCode**

- [ ] [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) · Easy
- [ ] [242. Valid Anagram](https://leetcode.com/problems/valid-anagram/) · Easy
- [ ] [1. Two Sum](https://leetcode.com/problems/two-sum/) · Easy
- [ ] [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/) · Medium
- [ ] [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) · Medium
- [ ] [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) · Medium

Extras for bonus points:

- [ ] [383. Ransom Note](https://leetcode.com/problems/ransom-note/) · Easy
- [ ] [36. Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) · Medium

### 5. Two Pointers

**Step 1: Learn**

- Moving inward from both ends
- A slow writer and a fast reader
- Why sorted input helps
- Python / Java: Two index variables in both languages

**Step 2: Implement**

- [ ] Pair with a given sum in a sorted array
- [ ] Remove duplicates from a sorted array in place

**Step 3: LeetCode**

- [ ] [344. Reverse String](https://leetcode.com/problems/reverse-string/) · Easy
- [ ] [125. Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) · Easy
- [ ] [977. Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) · Easy
- [ ] [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) · Medium
- [ ] [15. 3Sum](https://leetcode.com/problems/3sum/) · Medium
- [ ] [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/) · Medium

Extras for bonus points:

- [ ] [26. Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) · Easy
- [ ] [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) · Hard

### 6. Sliding Window

**Step 1: Learn**

- Fixed-size windows
- Windows that grow and shrink
- Keeping counts inside the window
- Python / Java: `dict` / `HashMap` for window counts

**Step 2: Implement**

- [ ] Largest sum of k elements in a row: first O(n·k), then O(n)

**Step 3: LeetCode**

- [ ] [643. Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) · Easy
- [ ] [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) · Medium
- [ ] [209. Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) · Medium
- [ ] [567. Permutation in String](https://leetcode.com/problems/permutation-in-string/) · Medium
- [ ] [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) · Medium

Extras for bonus points:

- [ ] [438. Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) · Medium
- [ ] [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) · Hard

### 7. Searching

**Step 1: Learn**

- Linear search vs binary search
- Lower bound and upper bound
- Binary search on the answer
- Python / Java: `bisect` / `Arrays.binarySearch`

**Step 2: Implement**

- [ ] Linear search, then binary search with a loop and with recursion
- [ ] Lower bound and upper bound

**Step 3: LeetCode**

- [ ] [704. Binary Search](https://leetcode.com/problems/binary-search/) · Easy
- [ ] [35. Search Insert Position](https://leetcode.com/problems/search-insert-position/) · Easy
- [ ] [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) · Medium
- [ ] [34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) · Medium
- [ ] [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) · Medium
- [ ] [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) · Medium

Extras for bonus points:

- [ ] [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) · Medium
- [ ] [4. Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) · Hard

### 8. Linked Lists

**Step 1: Learn**

- Nodes and references, linked list vs array
- Dummy head
- Fast and slow pointers
- Python / Java: Your own `Node` class in both languages

**Step 2: Implement**

- [ ] Singly linked list, part 1: insert at head, tail and index, traverse
- [ ] Singly linked list, part 2: delete, search, reverse
- [ ] Doubly linked list: insert, delete, traverse both ways
- [ ] Circular linked list: insert, delete, traverse once around

**Step 3: LeetCode**

- [ ] [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) · Easy
- [ ] [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) · Easy
- [ ] [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) · Easy
- [ ] [876. Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) · Easy
- [ ] [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) · Medium
- [ ] [143. Reorder List](https://leetcode.com/problems/reorder-list/) · Medium
- [ ] [146. LRU Cache](https://leetcode.com/problems/lru-cache/) · Medium

Extras for bonus points:

- [ ] [2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) · Medium
- [ ] [148. Sort List](https://leetcode.com/problems/sort-list/) · Medium
- [ ] [23. Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) · Hard

### 9. Stacks & Queues

**Step 1: Learn**

- Last in first out vs first in first out
- Why a circular queue reuses space
- Monotonic stack and monotonic deque
- Python / Java: `list`, `deque` / `ArrayDeque`

**Step 2: Implement**

- [ ] Stack on an array, and stack on a linked list
- [ ] Queue on a linked list
- [ ] Circular queue on a fixed-size array
- [ ] Deque: add and remove at both ends
- [ ] Next greater element with a monotonic stack

**Step 3: LeetCode**

- [ ] [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) · Easy
- [ ] [232. Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) · Easy
- [ ] [155. Min Stack](https://leetcode.com/problems/min-stack/) · Medium
- [ ] [622. Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) · Medium
- [ ] [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) · Medium
- [ ] [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) · Medium

Extras for bonus points:

- [ ] [225. Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues/) · Easy
- [ ] [641. Design Circular Deque](https://leetcode.com/problems/design-circular-deque/) · Medium
- [ ] [84. Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) · Hard
- [ ] [239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) · Hard

### 10. Trees & BST

**Step 1: Learn**

- Root, leaf, height, depth; full, complete and balanced trees
- Depth-first: preorder, inorder, postorder. Breadth-first: level order
- The BST ordering rule, and why balance matters
- Python / Java: Your own `TreeNode` class / also `TreeMap` in Java

**Step 2: Implement**

- [ ] Binary tree with recursive preorder, inorder and postorder
- [ ] The same three traversals with a stack
- [ ] Level order traversal with a queue, plus height and size
- [ ] BST: insert, search, min, max
- [ ] BST: delete (no child, one child, two children)
- [ ] AVL tree: rotations and balanced insert (optional)

**Step 3: LeetCode**

- [ ] [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) · Easy
- [ ] [226. Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) · Easy
- [ ] [100. Same Tree](https://leetcode.com/problems/same-tree/) · Easy
- [ ] [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) · Easy
- [ ] [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) · Medium
- [ ] [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) · Medium
- [ ] [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) · Medium
- [ ] [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) · Medium
- [ ] [105. Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) · Medium

Extras for bonus points:

- [ ] [110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) · Easy
- [ ] [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) · Medium
- [ ] [124. Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) · Hard
- [ ] [297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) · Hard

### 11. Heaps

**Step 1: Learn**

- A complete tree stored in an array
- Sift up and sift down
- Top-k problems, and why building a heap is O(n)
- Python / Java: `heapq` / `PriorityQueue`

**Step 2: Implement**

- [ ] Min heap: push, pop, peek
- [ ] Max heap, and building a heap from an array in O(n)
- [ ] Heap sort: O(n log n), in place

**Step 3: LeetCode**

- [ ] [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) · Easy
- [ ] [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) · Easy
- [ ] [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) · Medium
- [ ] [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) · Medium
- [ ] [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) · Medium

Extras for bonus points:

- [ ] [373. Find K Pairs with Smallest Sums](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/) · Medium
- [ ] [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) · Hard

### 12. Backtracking

**Step 1: Learn**

- Choose, explore, undo
- Drawing the decision tree
- Pruning branches early
- Python / Java: `list` / `ArrayList`, copying the path before saving it

**Step 2: Implement**

- [ ] All subsets and all combinations of size k
- [ ] All permutations

**Step 3: LeetCode**

- [ ] [78. Subsets](https://leetcode.com/problems/subsets/) · Medium
- [ ] [46. Permutations](https://leetcode.com/problems/permutations/) · Medium
- [ ] [39. Combination Sum](https://leetcode.com/problems/combination-sum/) · Medium
- [ ] [22. Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) · Medium
- [ ] [79. Word Search](https://leetcode.com/problems/word-search/) · Medium

Extras for bonus points:

- [ ] [17. Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) · Medium
- [ ] [51. N-Queens](https://leetcode.com/problems/n-queens/) · Hard
- [ ] [37. Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) · Hard

### 13. Graphs 1: Traversal

**Step 1: Learn**

- Directed, undirected and weighted graphs
- Adjacency matrix vs adjacency list
- BFS for fewest edges, DFS for exploring, topological order for dependencies
- Python / Java: `dict` of lists / `Map<Integer, List<Integer>>`

**Step 2: Implement**

- [ ] Graph as an adjacency matrix and as an adjacency list
- [ ] BFS, and shortest path when all edges are equal
- [ ] DFS with recursion and with a stack
- [ ] Cycle detection in undirected and directed graphs
- [ ] Topological sort (Kahn's algorithm)

**Step 3: LeetCode**

- [ ] [733. Flood Fill](https://leetcode.com/problems/flood-fill/) · Easy
- [ ] [200. Number of Islands](https://leetcode.com/problems/number-of-islands/) · Medium
- [ ] [133. Clone Graph](https://leetcode.com/problems/clone-graph/) · Medium
- [ ] [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) · Medium
- [ ] [547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/) · Medium
- [ ] [207. Course Schedule](https://leetcode.com/problems/course-schedule/) · Medium
- [ ] [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) · Medium

Extras for bonus points:

- [ ] [417. Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) · Medium
- [ ] [785. Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/) · Medium
- [ ] [127. Word Ladder](https://leetcode.com/problems/word-ladder/) · Hard

### 14. Graphs 2: Shortest Path & MST

**Step 1: Learn**

- Shortest path: one start or all pairs, with or without negative edges
- Minimum spanning tree (MST): the cheapest way to connect every node
- Union-find with path compression and rank
- Python / Java: `heapq` / `PriorityQueue`

**Step 2: Implement**

- [ ] Union-find: find, union, path compression, rank
- [ ] Dijkstra with a heap: no negative edges
- [ ] Bellman-Ford: handles negative edges, finds negative cycles
- [ ] Floyd-Warshall: every pair, O(V³)
- [ ] Kruskal's MST: sort the edges, then union-find
- [ ] Prim's MST: grow one tree with a heap

**Step 3: LeetCode**

- [ ] [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/) · Medium
- [ ] [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) · Medium
- [ ] [787. Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) · Medium
- [ ] [1334. Find the City With the Smallest Number of Neighbors at a Threshold Distance](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) · Medium
- [ ] [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) · Medium

Extras for bonus points:

- [ ] [1631. Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) · Medium
- [ ] [778. Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) · Hard

### 15. Greedy & Intervals

**Step 1: Learn**

- When the best local choice is safe
- Sorting intervals by start or by end
- Python / Java: Sorting with a key / `Comparator`

**Step 2: Implement**

- [ ] Activity selection
- [ ] Fractional knapsack
- [ ] Huffman coding (optional)

**Step 3: LeetCode**

- [ ] [455. Assign Cookies](https://leetcode.com/problems/assign-cookies/) · Easy
- [ ] [55. Jump Game](https://leetcode.com/problems/jump-game/) · Medium
- [ ] [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/) · Medium
- [ ] [134. Gas Station](https://leetcode.com/problems/gas-station/) · Medium
- [ ] [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) · Medium
- [ ] [763. Partition Labels](https://leetcode.com/problems/partition-labels/) · Medium

Extras for bonus points:

- [ ] [57. Insert Interval](https://leetcode.com/problems/insert-interval/) · Medium
- [ ] [135. Candy](https://leetcode.com/problems/candy/) · Hard

### 16. Dynamic Programming

**Step 1: Learn**

- State, transition, base case
- Memoization (top-down) vs table (bottom-up)
- Cutting the table down to save memory
- Python / Java: `@cache` / memo array

**Step 2: Implement**

- [ ] Fibonacci three ways: memo, table, two variables
- [ ] 0/1 knapsack
- [ ] Coin change (unbounded knapsack)
- [ ] Longest common subsequence
- [ ] Longest increasing subsequence: O(n²), then O(n log n)
- [ ] Edit distance

**Step 3: LeetCode**

- [ ] [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) · Easy
- [ ] [198. House Robber](https://leetcode.com/problems/house-robber/) · Medium
- [ ] [322. Coin Change](https://leetcode.com/problems/coin-change/) · Medium
- [ ] [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) · Medium
- [ ] [62. Unique Paths](https://leetcode.com/problems/unique-paths/) · Medium
- [ ] [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) · Medium
- [ ] [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) · Medium
- [ ] [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) · Medium
- [ ] [72. Edit Distance](https://leetcode.com/problems/edit-distance/) · Medium

Extras for bonus points:

- [ ] [139. Word Break](https://leetcode.com/problems/word-break/) · Medium
- [ ] [312. Burst Balloons](https://leetcode.com/problems/burst-balloons/) · Hard
- [ ] [10. Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) · Hard

### 17. Tries

**Step 1: Learn**

- Prefix tree: one node per letter
- Trie vs hash map for words
- Python / Java: `dict` children / `TrieNode[26]`

**Step 2: Implement**

- [ ] Trie: insert, search, startsWith, delete

**Step 3: LeetCode**

- [ ] [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) · Medium
- [ ] [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) · Medium

Extras for bonus points:

- [ ] [212. Word Search II](https://leetcode.com/problems/word-search-ii/) · Hard

### 18. Bits & Math

**Step 1: Learn**

- AND, OR, XOR, NOT, shifts
- Primes, GCD, modulo
- Python / Java: `^ & << >>` in both languages

**Step 2: Implement**

- [ ] Get, set, clear and toggle a bit; count set bits; power of two
- [ ] GCD, LCM and the sieve of Eratosthenes

**Step 3: LeetCode**

- [ ] [136. Single Number](https://leetcode.com/problems/single-number/) · Easy
- [ ] [191. Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) · Easy
- [ ] [268. Missing Number](https://leetcode.com/problems/missing-number/) · Easy
- [ ] [204. Count Primes](https://leetcode.com/problems/count-primes/) · Medium

Extras for bonus points:

- [ ] [338. Counting Bits](https://leetcode.com/problems/counting-bits/) · Easy
- [ ] [371. Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) · Medium
- [ ] [201. Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/) · Medium

### 19. Advanced: String Matching & Range Queries

**Step 1: Learn**

- Finding a pattern without starting over
- Answering range queries while the values change
- Python / Java: `str.find` / `String.indexOf`, to check your answers

**Step 2: Implement**

- [ ] KMP: build the prefix table, then search
- [ ] Rabin-Karp with a rolling hash
- [ ] Segment tree: build, query, update
- [ ] Fenwick tree (binary indexed tree) (optional)

**Step 3: LeetCode**

- [ ] [28. Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/) · Easy
- [ ] [5. Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) · Medium
- [ ] [307. Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/) · Medium

Extras for bonus points:

- [ ] [647. Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) · Medium
- [ ] [214. Shortest Palindrome](https://leetcode.com/problems/shortest-palindrome/) · Hard
