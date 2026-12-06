"""
303. Range Sum Query - Immutable (Easy)
https://leetcode.com/problems/range-sum-query-immutable/

요약: 정수 리스트 nums에서 [left, right] (left, right 범위 포함) 범위에 해당하는 요소들의 sum 리턴.
패턴: Arrays & Hashing
유형: Array, Design, Prefix Sum

접근: 호출될 때마다 [left, right]를 직접 순회해서 합을 구함 -> 시간: O(Q * N), 공간: O(1) (추가 자료구조 없음. self.nums는 입력 리스트 참조)
시간: O(Q * N) (Q: sumRange 호출 횟수, N: nums 길이)
- __init__은 nums 참조만 저장해서 O(1)
- sumRange 한 번은 구간 길이만큼 더하므로 최악 O(N)
- sumRange가 최대 Q번(10^4) 호출될 수 있어서 전체는 O(Q) * O(N) = O(Q * N)
공간: O(1)
- 추가 메모리 사용 없음 (self.nums는 입력 참조, rangeSum 변수만 사용)

놓쳤던 것:
- sumRange가 Q번까지 호출되는데, 호출마다 구간을 다시 돌아야 하는지?
- nums는 한 번 정해지면 안 바뀌는데, __init__에서 미리 해둘 수 있는 일은 없는지?

풀이 날짜: 2026-12-06
"""

class NumArray:

    # nums 정수 리스트와 함께 객체 초기화
    def __init__(self, nums: list[int]):
        self.nums = nums
        
    # nums에서 [left, right] (left, right 범위 포함) 범위에 해당하는 요소들의 sum 리턴
    def sumRange(self, left: int, right: int) -> int:
        rangeSum = 0
        for i in range(left, right + 1, 1):
            rangeSum += self.nums[i]
        return rangeSum


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
