"""
1. Two Sum (Easy)
https://leetcode.com/problems/two-sum/

요약: 배열에서 합이 target이 되는 두 인덱스 반환. 답은 정확히 하나.
패턴: Arrays & Hashing / 보수(complement) 찾기
유형: Junior, Array, Hash Table

접근: 순회하며 target - x가 해시맵에 있는지 확인, 없으면 x를 기록
시간: O(n)
- for문 O(N) * 각 루프에서의 `in seen` 체크(검색) O(1) = O(N)
공간: O(n)
- `seen` 해시맵 사용 → O(N)

풀이 날짜: 2026-09-01
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # 여기서 공간 복잡도 O(N)

        for i, n in enumerate(nums): # 시간 복잡도 O(N)
            m = target - n
            if m in seen:
                return [seen[m], i]
            seen[n] = i
