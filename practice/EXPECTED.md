# Day 4 예상 결과
참조의 기준은 e4e5b50500fced8cfd174d86ad00394c3e1539d2의 CSV 및 저장된 노트북 결과이다. 기존 모델 수치는 저장된 결과이며 새 환경에서 재실행해야 한다. 아래 직접 집계값은 실제 CSV의 행·열·라벨 및 평균을 대조하여 계산했다. 라이브러리 버전에 따라 모형 수치가 소폭 달라질 수 있으며 실제 출력과 차이 원인을 기록한다.

- Figure 1: 라벨별 활력도 변화량 Box plot(음성 n=3924, 양성 n=105) / 온도-활력도 산점도.
- Figure 2: 사건 기준 -7~-1일 평균 궤적. -7일 n=33, 평균 53.318182; -1일 n=35, 평균 32.165714. n은 관측 이벤트-일의 수이며 독립 개체수로 해석하지 않는다.
- Figure 3: 동일 test 예측값의 PR Curve와 AP. figure_provenance.json에서 fresh/reference 구분.
- Figure 4: 원자료 QC 예시와 별도 공급된 정제자료·모델입력의 흐름 구분.
- 출력: 300dpi PNG, PDF, SVG; 데이터 값·표본 수·단위·축·범례 확인. 한국어 캡션은 captions.md에 작성.
- 저장소 기존 그림 참조: results/thesis_eda_vitality_fixed.png, results/thesis_onset_trajectory.png, results/thesis_model_evaluation.png. 기존 그림과 픽셀 동일성이 아니라 수치 일치가 검증 기준이다.
