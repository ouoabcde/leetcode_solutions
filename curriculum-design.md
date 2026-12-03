# 자료구조 설계(Design) 문제 정복 커리큘럼 (LeetCode)

LeetCode의 `Design` 태그 문제들입니다. "LRU Cache를 구현하라"처럼 **클래스 하나를 설계하고 각 메서드를 요구된 시간 복잡도로 구현**하는 유형입니다.
면접에서 말하는 분산 시스템 설계(System Design)와는 다르며, 코딩 인터뷰에서 "자료구조를 조합해서 요구 복잡도를 맞출 수 있는가"를 묻는 문제입니다. 다만 LRU Cache, Rate Limiter, Hit Counter처럼 실제 시스템 컴포넌트를 축소한 문제가 많아 시스템 설계 면접의 기초 체력이 됩니다.

문제 번호는 모두 LeetCode 기준입니다. `(Premium)`은 유료 문제라 건너뛰어도 됩니다.

## 진행률

<!-- progress:start -->
![progress](https://img.shields.io/badge/progress-0%2F50%20%280%25%29-lightgrey)

`░░░░░░░░░░░░░░░░░░░░` **0 / 50** (0%) · 필수만 0 / 34 (0%)

| 유형 | 진행 | 완료 |
|------|------|------|
| 1. 기본 자료구조 직접 구현 | `░░░░░░░░░░░░░░░░░░░░` | 0 / 7 |
| 2. 해시맵 조합: 모든 연산 O(1) | `░░░░░░░░░░░░░░░░░░░░` | 0 / 9 |
| 3. 시간/버전 기반 조회 | `░░░░░░░░░░░░░░░░░░░░` | 0 / 7 |
| 4. 힙 기반: 스트림과 우선순위 | `░░░░░░░░░░░░░░░░░░░░` | 0 / 8 |
| 5. 트라이와 문자열 인코딩 | `░░░░░░░░░░░░░░░░░░░░` | 0 / 6 |
| 6. 반복자(Iterator) 설계 | `░░░░░░░░░░░░░░░░░░░░` | 0 / 5 |
| 7. 시나리오형 설계 | `░░░░░░░░░░░░░░░░░░░░` | 0 / 8 |
<!-- progress:end -->

## 진행 방식

- 설계 문제는 Easy가 적습니다. Easy 1~2개로 "클래스 뼈대 + 상태 관리"를 익히고 바로 Medium으로 넘어갑니다.
- 코드를 쓰기 전에 **연산별 요구 복잡도 표**를 먼저 적습니다. 이 표가 자료구조 선택을 결정합니다.
- 한 유형을 마치면 "어떤 자료구조를 왜 조합했는지"를 한 줄로 요약합니다.
- `(선택)` 문제는 시간이 남을 때. Hard는 유명한 것만 넣었고 모두 선택입니다.

## 설계 문제 접근법

1. **연산 목록과 목표 복잡도를 표로 적는다.** `get O(1)`, `put O(1)`, `getRandom O(1)` 처럼. 문제 설명에 복잡도가 명시되지 않았으면 호출 횟수 제한(보통 10^4 ~ 10^5)에서 역산한다.
2. **연산을 자료구조로 번역한다.**
   - 키로 O(1) 조회/갱신: 해시맵
   - 양 끝 O(1) 삽입/삭제, 중간 노드 O(1) 제거: 이중 연결 리스트
   - 임의 위치 O(1) 접근, 랜덤 선택: 배열(리스트)
   - 최솟값/최댓값 반복 조회: 힙
   - 가장 최근 것 기준 비교(다음 큰 값 등): 스택 / 모노토닉 스택
   - 시간 순으로 쌓이는 데이터에서 "특정 시점 이하 최신 값": 리스트에 append + 이분탐색
   - 접두사 검색: 트라이
3. **하나로 안 되면 둘을 조합한다.** 거의 모든 Medium 설계 문제는 두 자료구조의 조합이다. 핵심은 두 구조를 **항상 동기화**시키는 코드이며, 조합 패턴은 몇 개로 정해져 있다.
   - 해시맵 + 이중 연결 리스트: 순서가 있는 O(1) 캐시
   - 해시맵 + 배열(swap-and-pop): O(1) 삽입/삭제/랜덤
   - 해시맵 + 힙: 값 기준 우선순위 + 키 기준 조회
   - 해시맵 + 정렬된 리스트(이분탐색): 시간/버전 기반 조회
4. **힙에서 임의 삭제가 필요하면 지연 삭제(lazy deletion)를 쓴다.** 삭제 대신 "무효" 표시만 하고, pop 할 때 최신 상태와 비교해 무효 항목을 버린다.
5. **엣지 케이스를 먼저 정한다.** 빈 상태에서 조회, 용량 1, 같은 키 재삽입(값 갱신 + 순서 갱신), 존재하지 않는 키 삭제.
6. **클래스 상태를 최소화한다.** 메서드 간 공유되는 상태만 필드로 두고, 각 메서드가 어떤 불변식을 유지해야 하는지 주석으로 한 줄 적는다.

---

## 1. 기본 자료구조 직접 구현

클래스 뼈대 잡기, 내부 배열/포인터 관리 연습.

Easy
- [ ] [1603. Design Parking System](https://leetcode.com/problems/design-parking-system/)
- [ ] [706. Design HashMap](https://leetcode.com/problems/design-hashmap/)
- [ ] [232. Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/)

Medium
- [ ] [707. Design Linked List](https://leetcode.com/problems/design-linked-list/)
- [ ] [622. Design Circular Queue](https://leetcode.com/problems/design-circular-queue/)
- [ ] [641. Design Circular Deque](https://leetcode.com/problems/design-circular-deque/)
- [ ] (선택) [705. Design HashSet](https://leetcode.com/problems/design-hashset/)

## 2. 해시맵 조합: 모든 연산 O(1)

가장 자주 출제되는 핵심 유형. 해시맵 + 이중 연결 리스트, 해시맵 + 배열.

Easy
- [ ] [933. Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/)
- [ ] [1656. Design an Ordered Stream](https://leetcode.com/problems/design-an-ordered-stream/)

Medium
- [ ] [146. LRU Cache](https://leetcode.com/problems/lru-cache/)
- [ ] [380. Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/)
- [ ] [155. Min Stack](https://leetcode.com/problems/min-stack/)
- [ ] [1472. Design Browser History](https://leetcode.com/problems/design-browser-history/)
- [ ] (선택, Hard) [460. LFU Cache](https://leetcode.com/problems/lfu-cache/)
- [ ] (선택, Hard) [381. Insert Delete GetRandom O(1) - Duplicates allowed](https://leetcode.com/problems/insert-delete-getrandom-o1-duplicates-allowed/)
- [ ] (선택, Hard) [432. All O\`one Data Structure](https://leetcode.com/problems/all-oone-data-structure/)

## 3. 시간/버전 기반 조회

타임스탬프가 단조 증가한다는 조건을 이용해 리스트 + 이분탐색으로 푸는 유형. Rate Limiter, Hit Counter 같은 실무 컴포넌트의 축소판.

Medium
- [ ] [981. Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/)
- [ ] [1146. Snapshot Array](https://leetcode.com/problems/snapshot-array/)
- [ ] [1348. Tweet Counts Per Frequency](https://leetcode.com/problems/tweet-counts-per-frequency/)
- [ ] [1396. Design Underground System](https://leetcode.com/problems/design-underground-system/)
- [ ] [1797. Design Authentication Manager](https://leetcode.com/problems/design-authentication-manager/)
- [ ] (선택, Premium) [362. Design Hit Counter](https://leetcode.com/problems/design-hit-counter/)
- [ ] (선택, Premium, Easy) [359. Logger Rate Limiter](https://leetcode.com/problems/logger-rate-limiter/)

## 4. 힙 기반: 스트림과 우선순위

들어오는 데이터에서 최솟값/최댓값/중앙값을 계속 꺼내는 유형. 지연 삭제 패턴이 여기서 나온다.

Easy
- [ ] [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/)

Medium
- [ ] [1845. Seat Reservation Manager](https://leetcode.com/problems/seat-reservation-manager/)
- [ ] [2336. Smallest Number in Infinite Set](https://leetcode.com/problems/smallest-number-in-infinite-set/)
- [ ] [2034. Stock Price Fluctuation](https://leetcode.com/problems/stock-price-fluctuation/)
- [ ] [2353. Design a Food Rating System](https://leetcode.com/problems/design-a-food-rating-system/)
- [ ] [355. Design Twitter](https://leetcode.com/problems/design-twitter/)
- [ ] (선택, Hard) [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/)
- [ ] (선택, Hard) [895. Maximum Frequency Stack](https://leetcode.com/problems/maximum-frequency-stack/)

## 5. 트라이와 문자열 인코딩

접두사 검색, 와일드카드 매칭, 양방향 인코딩.

Medium
- [ ] [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/)
- [ ] [211. Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/)
- [ ] [1268. Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/)
- [ ] [535. Encode and Decode TinyURL](https://leetcode.com/problems/encode-and-decode-tinyurl/)
- [ ] (선택) [648. Replace Words](https://leetcode.com/problems/replace-words/)
- [ ] (선택, Premium) [271. Encode and Decode Strings](https://leetcode.com/problems/encode-and-decode-strings/)

## 6. 반복자(Iterator) 설계

"다음 원소를 미리 준비해두는" 패턴. 재귀 구조를 스택으로 평탄화하는 연습.

Medium
- [ ] [284. Peeking Iterator](https://leetcode.com/problems/peeking-iterator/)
- [ ] [173. Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/)
- [ ] [341. Flatten Nested List Iterator](https://leetcode.com/problems/flatten-nested-list-iterator/)
- [ ] (선택) [900. RLE Iterator](https://leetcode.com/problems/rle-iterator/)
- [ ] (선택, Premium) [251. Flatten 2D Vector](https://leetcode.com/problems/flatten-2d-vector/)

## 7. 시나리오형 설계

실제 서비스를 축소한 문제. 요구사항을 정확히 읽고 상태를 빠짐없이 관리하는 연습.

Medium
- [ ] [2043. Simple Bank System](https://leetcode.com/problems/simple-bank-system/)
- [ ] [1600. Throne Inheritance](https://leetcode.com/problems/throne-inheritance/)
- [ ] [2166. Design Bitset](https://leetcode.com/problems/design-bitset/)
- [ ] [2502. Design Memory Allocator](https://leetcode.com/problems/design-memory-allocator/)
- [ ] (선택, Hard) [297. Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)
- [ ] (선택, Hard) [1206. Design Skiplist](https://leetcode.com/problems/design-skiplist/)
- [ ] (선택, Hard, Premium) [588. Design In-Memory File System](https://leetcode.com/problems/design-in-memory-file-system/)
- [ ] (선택, Hard, Premium) [642. Design Search Autocomplete System](https://leetcode.com/problems/design-search-autocomplete-system/)

---

## 알고리즘 커리큘럼과 겹치는 문제

146, 155, 208, 211, 380, 703, 901, 981, 2336은 알고리즘 유형별 커리큘럼에도 들어 있습니다. 한쪽에서 풀었으면 양쪽 모두 체크해도 됩니다. 단, 설계 관점에서 다시 볼 때는 "연산별 복잡도 표를 먼저 쓰고 자료구조를 고르는" 과정을 의식적으로 반복하세요.
