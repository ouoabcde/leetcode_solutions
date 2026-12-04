"""
242. Valid Anagram (Easy)
https://leetcode.com/problems/valid-anagram/

요약: 두 문자열이 애너그램 관계인지 판별.
패턴: Arrays & Hashing
유형: Hash Table, String, Sorting

접근: 두 문자열에 등장하는 알파벳 소문자 각각의 갯수가 같으면 True -> 시간: O(N), 공간: O(1) (각 문자의 갯수를 저장하는 자료구조, 그치만 사이즈는 알파벳 전체 갯수 정도밖에 안됨)
시간: O(|s| + |t|) = O(N)
- for문을 s len, t len 만큼만 돌기 때문
공간: O(1)
- seenS, seenT 모두 길어봐야 알파벳 갯수만큼밖에 안됨

놓쳤던 것:
- v1 풀이랑 같은 풀이임. 더 간단한 풀이는 없는지?

풀이 날짜: 2026-12-03
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        seenS = {}
        seenT = {}
        
        for charS in s:
            if charS not in seenS:
                seenS[charS] = 1
            else:
                seenS[charS] += 1
        
        for charT in t:
            if charT not in seenS:
                return False
            
            if charT not in seenT:
                seenT[charT] = 1
            else:
                seenT[charT] += 1
        
        return True if seenS == seenT else False
