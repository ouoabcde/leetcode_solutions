# LeetCode 문제 풀이

코딩테스트 대비 LeetCode 풀이 기록입니다. 유형별로 문제를 정복해 나가며, 풀 때마다 커리큘럼 문서의 체크박스를 채웁니다.

## 커리큘럼

| 문서 | 내용 |
|------|------|
| [알고리즘 유형별 정복 커리큘럼](curriculum-algorithm.md) | Arrays & Hashing부터 DP까지 14개 유형. 유형별 Easy 2~3개 + Medium 3~4개. NeetCode 150과 LeetCode 75 기반 |
| [자료구조 설계(Design) 문제 정복 커리큘럼](curriculum-design.md) | LRU Cache, Time Based Key-Value Store 같은 `Design` 태그 문제. 7개 유형, 설계 접근법 포함 |

## 진행률

<!-- progress:start -->
- [알고리즘](curriculum-algorithm.md) `░░░░░░░░░░░░░░░░░░░░` **3 / 142** (2%)
- [설계](curriculum-design.md) `░░░░░░░░░░░░░░░░░░░░` **0 / 50** (0%)
- 전체 `░░░░░░░░░░░░░░░░░░░░` **3 / 192** (2%)
<!-- progress:end -->

## 진행 방식

- 유형별로 개념을 먼저 익히고, Easy로 패턴을 손에 익힌 뒤 Medium으로 넘어갑니다.
- 문제당 제한시간은 Easy 15분, Medium 30분. 시간이 지나면 정답을 보지 않고 접근법 힌트만 확인합니다.
- `(선택)` 문제는 시간이 남을 때 풉니다.
- 문제를 풀면 커리큘럼 문서의 `- [ ]`를 `- [x]`로 바꿉니다. 진행률 바는 push 할 때 GitHub Actions가 자동으로 갱신하며, 로컬에서는 `python3 scripts/update_progress.py`로 갱신할 수 있습니다.

## 폴더 구조

```
.
├── README.md
├── curriculum-algorithm.md
├── curriculum-design.md
├── scripts/
│   └── update_progress.py
├── .github/workflows/
│   └── progress.yml
└── solutions/
    ├── algorithms/
    │   ├── easy/
    │   │   └── 0001_two_sum/
    │   │       ├── 0001_two_sum_v1.py
    │   │       └── ...
    │   └── medium/
    │       └── 0049_group_anagrams/
    │           └── ...
    └── design/
        ├── easy/
        └── medium/
            └── 0146_lru_cache/
                └── ...
```

문제마다 `solutions/<커리큘럼>/<난이도>/<번호 4자리>_<문제 슬러그>/` 폴더를 만들고, 풀이를 `_v1.py`, `_v2.py`처럼 버전별로 남겨 개선 과정을 기록합니다.
각 파일 상단 주석에 접근법, 복잡도, 이전 버전에서 바꾼 점을 메모합니다. `(선택, Hard)` 문제를 풀면 같은 커리큘럼 아래 `hard/` 폴더를 추가합니다.
