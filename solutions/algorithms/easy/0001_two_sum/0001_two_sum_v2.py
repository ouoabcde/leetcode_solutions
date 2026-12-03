"""
1. Two Sum (Easy)
https://leetcode.com/problems/two-sum/

요약: 배열에서 합이 target이 되는 두 인덱스 반환. 답은 정확히 하나.
패턴: Arrays & Hashing
유형: Junior, Array, Hash Table

접근: 각 원소 n에 대해 뒤쪽 구간에서 보수(target - n)를 찾고, 있으면 그 인덱스를 반환
시간: O(n^2)
- for문 O(N) * 각 루프에서의 `in nums[i + 1:]` 체크(검색) O(N) = O(N^2)
공간: O(n)
- `nums[i + 1:]` 과 같이 슬라이스 처리할 때 슬라이스가 하나 생성됨 → O(N)

놓쳤던 것:
- `nums.index(target - n, i + 1)` 과 같이 인덱스 찾을 때 처리할 때 처리할 때 검색 시간 O(N)

풀이 날짜: 2026-09-01
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, n in enumerate(nums):
            if target - n in nums[i + 1:]:
                j = nums.index(target - n, i + 1)
                return [i, j]
