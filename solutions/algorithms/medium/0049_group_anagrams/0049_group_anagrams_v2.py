"""
49. Group Anagrams (Medium)
https://leetcode.com/problems/group-anagrams/

요약: 문자열 리스트 strs에서 애너그램 그룹을 찾아서 리턴.
패턴: Arrays & Hashing
유형: Array, Hash Table, String, Sorting

접근: 각 문자열을 정렬하지 않고 각 문자의 개수를 세어서 key로 하여 그룹화 -> 시간: O(N * K), 공간: O(N) (N은 문자열의 개수, K는 문자열의 최대 길이)
시간: O(N * K)
- 문자열 하나 처리 비용: chars 리스트 생성 O(26) + 각 문자의 개수 세기 O(K) + tuple 변환 O(26) + dict 조회(tuple 해시 계산) O(26)
  -> 순차 실행이라 더하기: O(K + 26) -> 상수 26을 지우면 O(K)
- 이걸 문자열 N개에 반복 -> O(N * (K + 26)) = O(N * K)
- 26을 곱하는 O(N * K * 26)이 아님: 글자마다 26칸을 훑는 중첩 구조가 아니기 때문
공간: O(N) (추가 공간 기준. 입력/출력 문자열 자체의 N * K는 제외)
- anagrams의 key: 길이 26 고정 tuple(문자열 길이 K와 무관)이 그룹마다 1개. 최악은 모든 문자열이 서로 다른 그룹일 때 key가 N개 -> O(26 * N)
- anagrams의 value: 원래 문자열을 복사하지 않고 가리키기만(참조) 함 -> 모든 그룹 합쳐 참조 총 N개라 O(N)
- 반복마다 만드는 chars 리스트 O(26)는 임시값이라 다음 반복에서 버려짐
- key와 value는 중첩이 아니라 나란히 저장되므로 더하기: O(26 * N + N) = O(N)
- 참고: append(s) 때 s가 직접 복사된다고 가정하면 value가 O(N * K)가 되어 O(26 * N + N * K) = O(N * K)
  -> 하지만 Python 리스트는 원소를 항상 참조(주소)로 저장하므로 문자열 내용은 복사되지 않음. 참조 하나는 O(1)이라 value는 O(N)
  -> 원본과 같은 객체를 공유해도 안전한 이유는 문자열이 immutable이라 한쪽에서 바꿔 다른 쪽이 영향받을 일이 없기 때문
  -> 문자열 내용 N * K는 원래 입력에 있던 것이라 추가 공간에서 제외 (v1 O(N * K) -> v2 O(N))

풀이 날짜: 2026-12-18
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # 리스트가 hashable 한가? -> 불가능.
        # 리스트를 tuple화하여 key로 이용은? -> 가능.

        anagrams = {}

        for s in strs:
            chars = [0] * (ord('z') - ord('a') + 1)
            for c in s:
                idx = ord('z') - ord(c)
                chars[idx] += 1
            if tuple(chars) not in anagrams:
                anagrams[tuple(chars)] = []
            anagrams[tuple(chars)].append(s)
        
        return list(anagrams.values())