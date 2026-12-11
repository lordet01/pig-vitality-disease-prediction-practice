# 공통 데이터 안내
원본 파일은 이 브랜치에 그대로 상속된다. 중복 업로드하거나 덮어쓰지 않는다.

| 파일 | 행 | 열 | 역할 |
|---|---:|---:|---|
| data/raw/pig_metadata.csv | 120 | 7 | 개체 정보 |
| data/raw/pig_daily_observations.csv | 5,045 | 21 | 일별 원 관찰 |
| data/raw/disease_events.csv | 36 | 9 | 합성 임상 이벤트 |
| data/clean/practice_dataset.csv | 4,269 | 28 | 사전 정제·라벨·변화량 제공 |
| practice/data/survey_demo.csv | 10 | 5 | 별도 합성 신뢰도 계산 |
| practice/data/stats_demo.csv | 18 | 5 | 별도 합성 독립/대응 검정 예시 |

원본 기준 커밋: e4e5b50500fced8cfd174d86ad00394c3e1539d2
- 반복측정 키: pig_id + observation_date; 개체 조인 키: pig_id.
- target: disease_next_3d. 임상발현일이 관찰일 다음날~3일에 있으면 1. 미래정보는 라벨 생성에만 사용.
- 4,783은 노트북의 QC 후보 수, 4,269는 저장소에 제공된 정제 자료, 4,029는 M0~M2 공통 입력 열 완전행 수. QC 후보에서 정제자료로 이어지는 생성 코드는 이 실습에서 재구현하지 않는다.
- survey_demo.csv 및 stats_demo.csv는 이 교육용으로 새로 작성한 작은 합성 예시이며 돼지 자료와 결합하지 않는다.
- 기존 root XLSX는 참고용이며 재현 분석의 기준은 위 CSV이다.

## 이 브랜치 입력
- data/raw/pig_metadata.csv
- data/raw/pig_daily_observations.csv
- data/raw/disease_events.csv
- data/clean/practice_dataset.csv
- docs/02_data_dictionary.md
- practice/data/survey_demo.csv
- practice/data/observation_form.csv
