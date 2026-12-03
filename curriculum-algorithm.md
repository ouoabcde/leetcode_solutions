# 알고리즘 유형별 정복 커리큘럼 (LeetCode Medium)

코딩테스트에 자주 나오는 유형을 하나씩 정복하기 위한 문제 목록입니다.
[NeetCode 150](https://neetcode.io/practice/practice/neetcode150)과 [LeetCode 75](https://leetcode.com/studyplan/leetcode-75/)를 유형별로 재구성했고, 모든 문제는 LeetCode 기준입니다.

## 진행률

<!-- progress:start -->
![progress](https://img.shields.io/badge/progress-0%2F142%20%280%25%29-lightgrey)

`░░░░░░░░░░░░░░░░░░░░` **0 / 142** (0%) · 필수만 0 / 107 (0%)

| 유형 | 진행 | 완료 |
|------|------|------|
| Arrays & Hashing + Prefix Sum | `░░░░░░░░░░░░░░░░░░░░` | 0 / 9 |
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
- [ ] 1. Two Sum
- [ ] 242. Valid Anagram
- [ ] 303. Range Sum Query - Immutable

Medium
- [ ] 49. Group Anagrams
- [ ] 347. Top K Frequent Elements
- [ ] 238. Product of Array Except Self
- [ ] 560. Subarray Sum Equals K
- [ ] (선택) 128. Longest Consecutive Sequence
- [ ] (선택) 36. Valid Sudoku

## Two Pointers

Easy
- [ ] 125. Valid Palindrome
- [ ] 283. Move Zeroes
- [ ] 392. Is Subsequence

Medium
- [ ] 167. Two Sum II - Input Array Is Sorted
- [ ] 15. 3Sum
- [ ] 11. Container With Most Water
- [ ] 1679. Max Number of K-Sum Pairs
- [ ] (선택, Hard) 42. Trapping Rain Water

## Sliding Window

Easy
- [ ] 121. Best Time to Buy and Sell Stock
- [ ] 643. Maximum Average Subarray I
- [ ] 219. Contains Duplicate II

Medium
- [ ] 3. Longest Substring Without Repeating Characters
- [ ] 1004. Max Consecutive Ones III
- [ ] 567. Permutation in String
- [ ] 424. Longest Repeating Character Replacement
- [ ] (선택) 1493. Longest Subarray of 1's After Deleting One Element

## Stack & Monotonic Stack

Easy
- [ ] 20. Valid Parentheses
- [ ] 1047. Remove All Adjacent Duplicates In String
- [ ] 232. Implement Queue using Stacks

Medium
- [ ] 155. Min Stack
- [ ] 150. Evaluate Reverse Polish Notation
- [ ] 739. Daily Temperatures
- [ ] 394. Decode String
- [ ] (선택) 735. Asteroid Collision
- [ ] (선택) 901. Online Stock Span
- [ ] (선택) 853. Car Fleet

## Binary Search

Easy
- [ ] 704. Binary Search
- [ ] 35. Search Insert Position
- [ ] 374. Guess Number Higher or Lower

Medium
- [ ] 74. Search a 2D Matrix
- [ ] 875. Koko Eating Bananas
- [ ] 153. Find Minimum in Rotated Sorted Array
- [ ] 33. Search in Rotated Sorted Array
- [ ] (선택) 162. Find Peak Element
- [ ] (선택) 2300. Successful Pairs of Spells and Potions

## Linked List

Easy
- [ ] 206. Reverse Linked List
- [ ] 21. Merge Two Sorted Lists
- [ ] 141. Linked List Cycle
- [ ] 876. Middle of the Linked List

Medium
- [ ] 19. Remove Nth Node From End of List
- [ ] 143. Reorder List
- [ ] 2. Add Two Numbers
- [ ] 138. Copy List with Random Pointer
- [ ] (선택) 328. Odd Even Linked List
- [ ] (선택) 146. LRU Cache

## Trees (DFS / BFS / BST)

Easy
- [ ] 226. Invert Binary Tree
- [ ] 104. Maximum Depth of Binary Tree
- [ ] 110. Balanced Binary Tree
- [ ] 543. Diameter of Binary Tree

Medium
- [ ] 102. Binary Tree Level Order Traversal
- [ ] 236. Lowest Common Ancestor of a Binary Tree
- [ ] 98. Validate Binary Search Tree
- [ ] 230. Kth Smallest Element in a BST
- [ ] (선택) 199. Binary Tree Right Side View
- [ ] (선택) 1448. Count Good Nodes in Binary Tree
- [ ] (선택) 105. Construct Binary Tree from Preorder and Inorder Traversal

## Heap / Priority Queue + Trie

Easy
- [ ] 703. Kth Largest Element in a Stream
- [ ] 1046. Last Stone Weight
- [ ] 700. Search in a Binary Search Tree

Medium
- [ ] 215. Kth Largest Element in an Array
- [ ] 973. K Closest Points to Origin
- [ ] 208. Implement Trie (Prefix Tree)
- [ ] 211. Design Add and Search Words Data Structure
- [ ] (선택) 621. Task Scheduler
- [ ] (선택) 2336. Smallest Number in Infinite Set

## Backtracking

Easy (입문)
- [ ] 1863. Sum of All Subset XOR Totals
- [ ] 78. Subsets
- [ ] 77. Combinations

Medium
- [ ] 46. Permutations
- [ ] 39. Combination Sum
- [ ] 17. Letter Combinations of a Phone Number
- [ ] 79. Word Search
- [ ] (선택) 90. Subsets II
- [ ] (선택) 40. Combination Sum II
- [ ] (선택) 131. Palindrome Partitioning

## Graphs I (BFS / DFS)

Easy
- [ ] 733. Flood Fill
- [ ] 997. Find the Town Judge
- [ ] 1971. Find if Path Exists in Graph

Medium
- [ ] 200. Number of Islands
- [ ] 695. Max Area of Island
- [ ] 994. Rotting Oranges
- [ ] 133. Clone Graph
- [ ] (선택) 841. Keys and Rooms
- [ ] (선택) 417. Pacific Atlantic Water Flow
- [ ] (선택) 1466. Reorder Routes to Make All Paths Lead to the City Zero

## Graphs II (위상정렬 / Union-Find / Dijkstra)

Easy (워밍업)
- [ ] 1971. Find if Path Exists in Graph (Union-Find로 다시 풀기)
- [ ] 1926. Nearest Exit from Entrance in Maze

Medium
- [ ] 207. Course Schedule
- [ ] 210. Course Schedule II
- [ ] 547. Number of Provinces
- [ ] 743. Network Delay Time
- [ ] (선택) 684. Redundant Connection
- [ ] (선택) 1584. Min Cost to Connect All Points
- [ ] (선택) 399. Evaluate Division

## Greedy + Intervals

Easy
- [ ] 605. Can Place Flowers
- [ ] 455. Assign Cookies
- [ ] 53. Maximum Subarray

Medium
- [ ] 55. Jump Game
- [ ] 134. Gas Station
- [ ] 56. Merge Intervals
- [ ] 435. Non-overlapping Intervals
- [ ] (선택) 45. Jump Game II
- [ ] (선택) 452. Minimum Number of Arrows to Burst Balloons
- [ ] (선택) 57. Insert Interval
- [ ] (선택) 763. Partition Labels

## DP 1-D

Easy
- [ ] 70. Climbing Stairs
- [ ] 746. Min Cost Climbing Stairs
- [ ] 1137. N-th Tribonacci Number

Medium
- [ ] 198. House Robber
- [ ] 213. House Robber II
- [ ] 322. Coin Change
- [ ] 300. Longest Increasing Subsequence
- [ ] 139. Word Break
- [ ] (선택) 416. Partition Equal Subset Sum
- [ ] (선택) 5. Longest Palindromic Substring
- [ ] (선택) 152. Maximum Product Subarray

## DP 2-D + Bit Manipulation

Easy
- [ ] 136. Single Number
- [ ] 338. Counting Bits
- [ ] 62. Unique Paths

Medium
- [ ] 1143. Longest Common Subsequence
- [ ] 64. Minimum Path Sum
- [ ] 518. Coin Change II
- [ ] 72. Edit Distance
- [ ] (선택) 714. Best Time to Buy and Sell Stock with Transaction Fee
- [ ] (선택) 221. Maximal Square
- [ ] (선택) 120. Triangle

## 번외. Matrix / Math + Design

- [ ] 48. Rotate Image
- [ ] 54. Spiral Matrix
- [ ] 73. Set Matrix Zeroes
- [ ] 202. Happy Number
- [ ] 50. Pow(x, n)
- [ ] 146. LRU Cache
- [ ] 380. Insert Delete GetRandom O(1)
