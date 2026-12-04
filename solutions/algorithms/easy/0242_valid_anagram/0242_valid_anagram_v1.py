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
- sCharCount, tCharCount 모두 길어봐야 알파벳 갯수만큼밖에 안됨

놓쳤던 것:
- 세기 시작하기 전에 바로 걸러낼 조건은 없는지?
- 키를 하나씩 비교하는 루프를 직접 짜야 하는지?

풀이 날짜: 2026-09-04
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # 1. 두 문자열에 등장하는 알파벳 소문자 각각의 갯수가 같으면 True -> 시간: O(N), 공간: O(1) (각 문자의 갯수를 저장하는 자료구조, 그치만 사이즈는 알파벳 전체 갯수 정도밖에 안됨)
        # 2. 또는 두 문자열의 각 문자를 sorting 했을때, 각 인덱스가 같은 글자면 True -> 시간: O(NlogN), 공간: O(N) (sorted 함수가 길이만큼의 리스트를 새로 만들기 때문)
        # 1번 방법이 더 효율적이므로 1번 방법 채택
        sCharCount = {}
        tCharCount = {}
        
        for char in s:
            if char in sCharCount:
                sCharCount[char] += 1
            else:
                sCharCount[char] = 1
        for char in t:
            if char in tCharCount:
                tCharCount[char] += 1
            else:
                tCharCount[char] = 1
        
        if len(sCharCount) != len(tCharCount):
            return False
        
        for char in sCharCount.keys():
            if char not in tCharCount:
                return False
            if sCharCount[char] != tCharCount[char]:
                return False
        
        return True
