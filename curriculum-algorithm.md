# 알고리즘 유형별 정복 커리큘럼 (LeetCode Medium)

코딩테스트에 자주 나오는 유형을 하나씩 정복하기 위한 문제 목록입니다.
[NeetCode 150](https://neetcode.io/practice/practice/neetcode150)과 [LeetCode 75](https://leetcode.com/studyplan/leetcode-75/)를 유형별로 재구성했고, 모든 문제는 LeetCode 기준입니다.

## 진행률

<!-- progress:start -->
![progress](https://img.shields.io/badge/progress-1%2F142%20%281%25%29-red)

`░░░░░░░░░░░░░░░░░░░░` **1 / 142** (1%) · 필수만 1 / 107 (1%)

| 유형 | 진행 | 완료 |
|------|------|------|
| Arrays & Hashing + Prefix Sum | `██░░░░░░░░░░░░░░░░░░` | 1 / 9 |
| Two Pointers | `░░░░░░░░░░░░░░░░░░░░` | 0 / 8 |
| Sliding Window | `░░░░░░░░░░░░░░░░░░░░` | 0 / 8 |
| Stack & Monotonic Stack | `░░░░░░░░░░░░░░░░░░░░` | 0 / 10 |
| Binary Search | `░░░░░░░░░░░░░░░░░░░░` | 0 / 9 |
| Linked List | `░░░░░░░░░░░░░░░░░░░░` | 0 / 10 |
| Trees (DFS / BFS / BST) | `░░░░░░░░░░░░░░░░░░░░` | 0 / 11 |
| Heap / Priority Queue + Trie | `░░░░░░░░░░░░░░░░░░░░` | 0 / 9 |
| Backtracking | `░░░░░░░░░░░░░░░░░░░░` | 0 / 10 |
| Graphs I (BFS / DFS) | `░░░░░░░░░░░░░░░░░░░░` | 0 / 10 |
| Graphs II (위상정렬 / Union-Find / Dijkstra) | `░░░░░░░░░░░░░░░░░░░░` | 0 / 9 |
| Greedy + Intervals | `░░░░░░░░░░░░░░░░░░░░` | 0 / 11 |
| DP 1-D | `░░░░░░░░░░░░░░░░░░░░` | 0 / 11 |
| DP 2-D + Bit Manipulation | `░░░░░░░░░░░░░░░░░░░░` | 0 / 10 |
| 번외. Matrix / Math + Design | `░░░░░░░░░░░░░░░░░░░░` | 0 / 7 |
<!-- progress:end -->

## 진행 방식

- 유형별로 **개념을 먼저 익히고**, Easy로 패턴을 손에 익힌 뒤 Medium으로 넘어갑니다.
- 문제당 제한시간은 Easy 15분, Medium 30분. 시간이 지나면 정답을 보지 않고 접근법 힌트만 확인합니다.
- `(선택)` 문제는 시간이 남을 때 풉니다. 건너뛰어도 유형은 완성됩니다.
- 한 유형을 마치면 그 유형의 접근법을 한 줄로 요약해봅니다.

## 유형 요약

| 유형 | 핵심 아이디어 |
|------|--------------|
| Arrays & Hashing + Prefix Sum | 해시로 O(n), 누적합으로 구간 합 O(1) |
| Two Pointers | 정렬된 배열에서 양끝 포인터를 좁혀가기 |
| Sliding Window | 가변 윈도우를 확장/수축하며 조건 유지 |
| Stack & Monotonic Stack | 괄호 매칭, 후위 표기, 다음 큰 원소 |
| Binary Search | 인덱스뿐 아니라 "답"을 이분탐색 |
| Linked List | 더미 노드, 느린/빠른 포인터, 역순 |
| Trees | 재귀 반환값 설계, 레벨 순회, BST 성질 |
| Heap + Trie | Top-K, 접두사 트리 |
| Backtracking | 선택/비선택 트리와 되돌리기 |
| Graphs I | 격자 BFS/DFS, 인접 리스트 |
| Graphs II | 위상정렬, Union-Find, Dijkstra |
| Greedy + Intervals | 정렬 후 탐욕 선택, 구간 병합 |
| DP 1-D | 상태 정의와 점화식 |
| DP 2-D + Bit Manipulation | 격자/문자열 DP, 비트 연산 |

---

## Arrays & Hashing + Prefix Sum

Easy
- [x] [1. Two Sum](https://leetcode.com/problems/two-sum/)
- [x] [242. Valid Anagram](https://leetcode.com/problems/valid-anagram/)
- [ ] [303. Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/)

Medium
- [ ] [49. Group Anagrams](https://leetcode.com/problems/group-anagrams/)
- [ ] [347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/)
- [ ] [238. Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)
- [ ] [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)
- [ ] (선택) [128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/)
- [ ] (선택) [36. Valid Sudoku](https://leetcode.com/problems/valid-sudoku/)

## Two Pointers

Easy
- [ ] [125. Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)
- [ ] [283. Move Zeroes](https://leetcode.com/problems/move-zeroes/)
- [ ] [392. Is Subsequence](https://leetcode.com/problems/is-subsequence/)

Medium
- [ ] [167. Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)
- [ ] [15. 3Sum](https://leetcode.com/problems/3sum/)
- [ ] [11. Container With Most Water](https://leetcode.com/problems/container-with-most-water/)
- [ ] [1679. Max Number of K-Sum Pairs](https://leetcode.com/problems/max-number-of-k-sum-pairs/)
- [ ] (선택, Hard) [42. Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)

## Sliding Window

Easy
- [ ] [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
- [ ] [643. Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/)
- [ ] [219. Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/)

Medium
- [ ] [3. Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- [ ] [1004. Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/)
- [ ] [567. Permutation in String](https://leetcode.com/problems/permutation-in-string/)
- [ ] [424. Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)
- [ ] (선택) [1493. Longest Subarray of 1's After Deleting One Element](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/)

## Stack & Monotonic Stack

Easy
- [ ] [20. Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)
- [ ] [1047. Remove All Adjacent Duplicates In String](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/)
- [ ] [232. Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/)

Medium
- [ ] [155. Min Stack](https://leetcode.com/problems/min-stack/)
- [ ] [150. Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/)
- [ ] [739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)
- [ ] [394. Decode String](https://leetcode.com/problems/decode-string/)
- [ ] (선택) [735. Asteroid Collision](https://leetcode.com/problems/asteroid-collision/)
- [ ] (선택) [901. Online Stock Span](https://leetcode.com/problems/online-stock-span/)
- [ ] (선택) [853. Car Fleet](https://leetcode.com/problems/car-fleet/)

## Binary Search

Easy
- [ ] [704. Binary Search](https://leetcode.com/problems/binary-search/)
- [ ] [35. Search Insert Position](https://leetcode.com/problems/search-insert-position/)
- [ ] [374. Guess Number Higher or Lower](https://leetcode.com/problems/guess-number-higher-or-lower/)

Medium
- [ ] [74. Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/)
- [ ] [875. Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)
- [ ] [153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)
- [ ] [33. Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)
- [ ] (선택) [162. Find Peak Element](https://leetcode.com/problems/find-peak-element/)
- [ ] (선택) [2300. Successful Pairs of Spells and Potions](https://leetcode.com/problems/successful-pairs-of-spells-and-potions/)

## Linked List

Easy
- [ ] [206. Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)
- [ ] [21. Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)
- [ ] [141. Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)
- [ ] [876. Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/)

Medium
- [ ] [19. Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
- [ ] [143. Reorder List](https://leetcode.com/problems/reorder-list/)
- [ ] [2. Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)
- [ ] [138. Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/)
- [ ] (선택) [328. Odd Even Linked List](https://leetcode.com/problems/odd-even-linked-list/)
- [ ] (선택) [146. LRU Cache](https://leetcode.com/problems/lru-cache/)

## Trees (DFS / BFS / BST)

Easy
- [ ] [226. Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/)
- [ ] [104. Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)
- [ ] [110. Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/)
- [ ] [543. Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/)

Medium
- [ ] [102. Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)
- [ ] [236. Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)
- [ ] [98. Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)
- [ ] [230. Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/)
- [ ] (선택) [199. Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/)
- [ ] (선택) [1448. Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/)
- [ ] (선택) [105. Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)

## Heap / Priority Queue + Trie

Easy
- [ ] [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/)
- [ ] [1046. Last Stone Weight](https://leetcode.com/problems/last-stone-weight/)
- [ ] [700. Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/)

Medium
- [ ] [215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)
- [ ] [973. K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/)
- [ ] [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/)
- [ ] [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/)
- [ ] (선택) [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/)
- [ ] (선택) [2336. Smallest Number in Infinite Set](https://leetcode.com/problems/smallest-number-in-infinite-set/)

## Backtracking

Easy (입문)
- [ ] [1863. Sum of All Subset XOR Totals](https://leetcode.com/problems/sum-of-all-subset-xor-totals/)
- [ ] [78. Subsets](https://leetcode.com/problems/subsets/)
- [ ] [77. Combinations](https://leetcode.com/problems/combinations/)

Medium
- [ ] [46. Permutations](https://leetcode.com/problems/permutations/)
- [ ] [39. Combination Sum](https://leetcode.com/problems/combination-sum/)
- [ ] [17. Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)
- [ ] [79. Word Search](https://leetcode.com/problems/word-search/)
- [ ] (선택) [90. Subsets II](https://leetcode.com/problems/subsets-ii/)
- [ ] (선택) [40. Combination Sum II](https://leetcode.com/problems/combination-sum-ii/)
- [ ] (선택) [131. Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/)

## Graphs I (BFS / DFS)

Easy
- [ ] [733. Flood Fill](https://leetcode.com/problems/flood-fill/)
- [ ] [997. Find the Town Judge](https://leetcode.com/problems/find-the-town-judge/)
- [ ] [1971. Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/)

Medium
- [ ] [200. Number of Islands](https://leetcode.com/problems/number-of-islands/)
- [ ] [695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/)
- [ ] [994. Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)
- [ ] [133. Clone Graph](https://leetcode.com/problems/clone-graph/)
- [ ] (선택) [841. Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/)
- [ ] (선택) [417. Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/)
- [ ] (선택) [1466. Reorder Routes to Make All Paths Lead to the City Zero](https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero/)

## Graphs II (위상정렬 / Union-Find / Dijkstra)

Easy (워밍업)
- [ ] [1971. Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) (Union-Find로 다시 풀기)
- [ ] [1926. Nearest Exit from Entrance in Maze](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/)

Medium
- [ ] [207. Course Schedule](https://leetcode.com/problems/course-schedule/)
- [ ] [210. Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)
- [ ] [547. Number of Provinces](https://leetcode.com/problems/number-of-provinces/)
- [ ] [743. Network Delay Time](https://leetcode.com/problems/network-delay-time/)
- [ ] (선택) [684. Redundant Connection](https://leetcode.com/problems/redundant-connection/)
- [ ] (선택) [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/)
- [ ] (선택) [399. Evaluate Division](https://leetcode.com/problems/evaluate-division/)

## Greedy + Intervals

Easy
- [ ] [605. Can Place Flowers](https://leetcode.com/problems/can-place-flowers/)
- [ ] [455. Assign Cookies](https://leetcode.com/problems/assign-cookies/)
- [ ] [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)

Medium
- [ ] [55. Jump Game](https://leetcode.com/problems/jump-game/)
- [ ] [134. Gas Station](https://leetcode.com/problems/gas-station/)
- [ ] [56. Merge Intervals](https://leetcode.com/problems/merge-intervals/)
- [ ] [435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/)
- [ ] (선택) [45. Jump Game II](https://leetcode.com/problems/jump-game-ii/)
- [ ] (선택) [452. Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/)
- [ ] (선택) [57. Insert Interval](https://leetcode.com/problems/insert-interval/)
- [ ] (선택) [763. Partition Labels](https://leetcode.com/problems/partition-labels/)

## DP 1-D

Easy
- [ ] [70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)
- [ ] [746. Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/)
- [ ] [1137. N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/)

Medium
- [ ] [198. House Robber](https://leetcode.com/problems/house-robber/)
- [ ] [213. House Robber II](https://leetcode.com/problems/house-robber-ii/)
- [ ] [322. Coin Change](https://leetcode.com/problems/coin-change/)
- [ ] [300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/)
- [ ] [139. Word Break](https://leetcode.com/problems/word-break/)
- [ ] (선택) [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/)
- [ ] (선택) [5. Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)
- [ ] (선택) [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/)

## DP 2-D + Bit Manipulation

Easy
- [ ] [136. Single Number](https://leetcode.com/problems/single-number/)
- [ ] [338. Counting Bits](https://leetcode.com/problems/counting-bits/)
- [ ] [62. Unique Paths](https://leetcode.com/problems/unique-paths/)

Medium
- [ ] [1143. Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/)
- [ ] [64. Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/)
- [ ] [518. Coin Change II](https://leetcode.com/problems/coin-change-ii/)
- [ ] [72. Edit Distance](https://leetcode.com/problems/edit-distance/)
- [ ] (선택) [714. Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/)
- [ ] (선택) [221. Maximal Square](https://leetcode.com/problems/maximal-square/)
- [ ] (선택) [120. Triangle](https://leetcode.com/problems/triangle/)

## 번외. Matrix / Math + Design

- [ ] [48. Rotate Image](https://leetcode.com/problems/rotate-image/)
- [ ] [54. Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)
- [ ] [73. Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/)
- [ ] [202. Happy Number](https://leetcode.com/problems/happy-number/)
- [ ] [50. Pow(x, n)](https://leetcode.com/problems/powx-n/)
- [ ] [146. LRU Cache](https://leetcode.com/problems/lru-cache/)
- [ ] [380. Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/)
