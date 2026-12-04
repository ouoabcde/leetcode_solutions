"""
242. Valid Anagram (Easy)
https://leetcode.com/problems/valid-anagram/

요약: 두 문자열이 애너그램 관계인지 판별.
패턴: Arrays & Hashing
유형: Hash Table, String, Sorting

접근: 문자열 sorting 후 같은지 비교하면 됨
- NeetCode v2 풀이
시간: O(N log N)
- sorted 함수는 파이썬 내장 함수로 시간 복잡도가 O(N log N)임
공간: O(N)
- sorted 함수는 새로운 리스트를 생성하여 반환하기 때문에 공간 복잡도가 O(N)임

풀이 날짜: 2026-12-04
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
