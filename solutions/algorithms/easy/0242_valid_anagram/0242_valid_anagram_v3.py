"""
242. Valid Anagram (Easy)
https://leetcode.com/problems/valid-anagram/

요약: 두 문자열이 애너그램 관계인지 판별.
패턴: Arrays & Hashing
유형: Hash Table, String, Sorting

접근: 두 문자열에 등장하는 알파벳 소문자 각각의 갯수가 같으면 True -> 시간: O(N), 공간: O(1) (각 문자의 갯수를 저장하는 자료구조, 그치만 사이즈는 알파벳 전체 갯수 정도밖에 안됨)
- NeetCode v1 풀이
시간: O(N)
- for문을 s len 만큼만 돌기 때문
공간: O(1)
- countS, countT 모두 길어봐야 알파벳 갯수만큼밖에 안됨

풀이 날짜: 2026-12-03
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countS = {}
        countT = {}

        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        
        return True if countS == countT else False
