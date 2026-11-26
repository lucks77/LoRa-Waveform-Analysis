# EXOLAUNCH 8" 소형위성 분리 어댑터 — 계통도 (사진 기반 추정)

![schematic](schematic.png)

- `schematic.svg` : 원본 벡터 도면 (편집 가능)
- `schematic.png` : 미리보기

## 사진에서 확인한 구성
- 상부 링(위성측): 그루브 부싱 12개, 30° 간격, 장착 탭 4개
- 하부 링(발사체측): 녹색 Ti 클램프 조 12개, 레버 링키지 + 인장 스프링(대형 2, 소형 4)
- "LAUNCH" 카본 커버 액추에이터 하우징 (S/N C0804BA21F003), 측면 D-sub 커넥터, 상면 플런저(분리 감지 추정)

## 주의
핀 배정·소자 종류·전기값은 **예시/추정**입니다. 실제 비행/시험에는 Exolaunch ICD·User Manual 값을 사용하세요.

## 기계 도면 (추정 형상도)
![drawing](drawing.png)

- `drawing.svg` / `drawing.png` : 평면도·정면도·단면 A-A·해제 동작 상세·부품표·표제란
- `gen_drawing.py` : 도면 생성 스크립트 (치수 수정 후 `python3 gen_drawing.py` 재실행)
- ⌀203.2 mm(8") 인터페이스 외 모든 치수는 REF(참고치) — 실측으로 확정 필요
