"""
1. Two Sum (Easy)
https://leetcode.com/problems/two-sum/

요약: 배열에서 합이 target이 되는 두 인덱스 반환. 답은 정확히 하나.
패턴: Arrays & Hashing
유형: Junior, Array, Hash Table

접근: 실제로 배열을 n*n번 돌기 때문에 시간 복잡도가 O(n^2) 이 나오게 됨. 매우 비효율적인 방법
시간: O(n^2)
- 중첩 반복문 사용
공간: O(1)
- 추가 메모리 사용 없음 (변수 i, j만 사용)

놓쳤던 것:
- 중첩 반복문 사용 안하고는 풀 수 없는지?

풀이 날짜: 2026-09-01
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
    # nums[i] + nums[j] == target
    # target - nums[i] == nums[j]
    # 10^4 = 10000
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
