"""
303. Range Sum Query - Immutable (Easy)
https://leetcode.com/problems/range-sum-query-immutable/

요약: 정수 리스트 nums에서 [left, right] (left, right 범위 포함) 범위에 해당하는 요소들의 sum 리턴.
패턴: Arrays & Hashing
유형: Array, Design, Prefix Sum

접근: 호출될 때마다 미리 계산해둔 sums 배열을 사용해서 합을 구함 -> 시간: O(N + Q), 공간: O(N) (self.sums는 미리 계산해둔 합 배열)
시간: O(N + Q)
- __init__은 O(N)
- sumRange는 상수 시간 O(1)
- sumRange가 최대 Q번 호출될 수 있어서 전체는 O(N) + O(Q) * O(1) = O(N + Q)
공간: O(N)
- self.sums 배열 사용 (미리 계산해둔 합 배열)

풀이 날짜: 2026-12-06
"""

class NumArray:

    def __init__(self, nums: list[int]):
        self.sums = [0] * len(nums)

        for i in range(len(nums)):
            if i == 0:
                self.sums[i] = nums[i]
            else:
                self.sums[i] = self.sums[i - 1] + nums[i]
        
    # nums에서 [left, right] (left, right 범위 포함) 범위에 해당하는 요소들의 sum 리턴
    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.sums[right]
        return self.sums[right] - self.sums[left - 1]

# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
