"""
49. Group Anagrams (Medium)
https://leetcode.com/problems/group-anagrams/

요약: 문자열 리스트 strs에서 애너그램 그룹을 찾아서 리턴.
패턴: Arrays & Hashing
유형: Array, Hash Table, String, Sorting

접근: 각 문자열을 정렬한 후 그 정렬된 문자열을 key로 하여 그룹화 -> 시간: O(N * KlogK), 공간: O(N * K) (N은 문자열의 개수, K는 문자열의 최대 길이)
시간: O(N * KlogK)
- 문자열 하나 처리 비용: 정렬 O(KlogK) + join O(K) + dict 조회(해시 계산) O(K) -> 가장 큰 O(KlogK)만 남음
- 이걸 문자열 N개에 반복 -> O(N * KlogK)
공간: O(N * K)
- anagrams의 key: 정렬된 문자열(길이 최대 K)이 그룹마다 1개. 최악은 모든 문자열이 서로 다른 그룹일 때 key가 N개 -> O(N * K)
- anagrams의 value: 원래 문자열을 복사하지 않고 가리키기만(참조) 함 -> 참조 N개라 O(N)
- 반복마다 만드는 sorted(s) 리스트 O(K)는 임시값이라 다음 반복에서 버려짐
- 합치면 key가 지배 -> O(N * K)

좀 더 생각해볼 것: O(N * KlogK) -> O(N * K)로 줄이는 방향
- 정렬을 이용하지 않고 key를 만들 수 있을까? 병목은 문자열마다 하는 정렬 O(KlogK)이고, 정렬은 "애너그램인지" 판별하는 한 가지 수단일 뿐임
- 애너그램의 본질 = "각 문자가 몇 번 등장하는지(빈도)가 같다" -> 빈도 자체를 key로 쓰면 됨
- 제약상 문자는 소문자 a-z(26개)로 고정 -> 길이 26짜리 카운트 배열에 인덱스로 문자를 표현(ord(c) - ord('a'))하면 O(K)에 key 생성 가능
- dict를 key로 쓰려다 막혔던 아이디어와 같은 방향. list도 unhashable이니 tuple로 바꿔서 key로 사용
- 문자열 하나 비용: 배열 생성 O(26) + 카운팅 O(K) + tuple 변환/해시 O(26) -> 순차 실행이라 더하기 O(K + 26)
  -> 전체 O(N * (K + 26)) = O(N * K). (곱하기 O(N * K * 26)이 아님: 글자마다 26칸을 훑는 구조가 아니기 때문)
- 공간: key가 K와 무관한 고정 길이 26 -> key 전체 O(26 * N), value 참조 O(N) -> O(N)
- 단, K <= 100이라 logK가 작아서 실측 속도는 v1과 큰 차이가 없거나 오히려 느릴 수도 있음 (26칸 배열/tuple 생성 상수 비용)

풀이 날짜: 2026-12-10
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = {} # { {'e':1, 'a':1, 't':1}: ["eat", "ate", "tea"], ... } 이런 식으로 되나? -> 안됨. dict의 key로 dict는 불가능. dict의 key는 hashable한 값만 가능.
        # { sortedStr1: [...], sortedStr2: [...], ... } -> 각 s에 대해 sorting 하는데에 klogk (k <= 100)

        for s in strs:
            # sortedS = str(sorted(s))
            sortedS = ''.join(sorted(s)) # 이게 기억이 안났었음 ㅋㅋ 외우자
            if sortedS not in anagrams:
                anagrams[sortedS] = []
            anagrams[sortedS].append(s)
        
        return list(anagrams.values())