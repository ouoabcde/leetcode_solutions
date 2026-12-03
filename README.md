# LeetCode 문제 풀이

코딩테스트 대비 LeetCode 풀이 기록입니다. 유형별로 문제를 정복해 나가며, 풀 때마다 커리큘럼 문서의 체크박스를 채웁니다.

## 커리큘럼

| 문서 | 내용 |
|------|------|
| [알고리즘 유형별 정복 커리큘럼](curriculum-algorithm.md) | Arrays & Hashing부터 DP까지 14개 유형. 유형별 Easy 2~3개 + Medium 3~4개. NeetCode 150과 LeetCode 75 기반 |
| [자료구조 설계(Design) 문제 정복 커리큘럼](curriculum-design.md) | LRU Cache, Time Based Key-Value Store 같은 `Design` 태그 문제. 7개 유형, 설계 접근법 포함 |

## 진행 방식

- 유형별로 개념을 먼저 익히고, Easy로 패턴을 손에 익힌 뒤 Medium으로 넘어갑니다.
- 문제당 제한시간은 Easy 15분, Medium 30분. 시간이 지나면 정답을 보지 않고 접근법 힌트만 확인합니다.
- `(선택)` 문제는 시간이 남을 때 풉니다.

## 폴더 구조

```
.
├── README.md
├── curriculum-algorithm.md
├── curriculum-design.md
└── solutions/
    ├── algorithms/
    │   ├── easy/
    │   │   ├── 0001-two-sum/
    │   │   └── ...
    │   └── medium/
    │       ├── 0049-group-anagrams/
    │       └── ...
    └── design/
        ├── easy/
        │   ├── 0933-number-of-recent-calls/
        │   └── ...
        └── medium/
            ├── 0146-lru-cache/
            └── ...
```

풀이는 `solutions/<커리큘럼>/<난이도>/<번호 4자리>-<문제 슬러그>/` 아래에 두고, 폴더마다 풀이 코드와 접근법 메모를 함께 남깁니다.
`(선택, Hard)` 문제를 풀면 같은 커리큘럼 아래 `hard/` 폴더를 추가합니다.
