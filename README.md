# DAY 02. 측정 도구·설문 설계와 데이터 수집
전남대학교 제5기 교수 AI ADVANCED 과정 | 2027-01-18

공통 연구: 카메라 기반 돼지 일별 활력도 변화와 향후 3일 이내 질병 위험 예측. 모든 데이터는 교육용 합성자료이다.

## 1. 학습 차시

| 차시 | 강의 제목 | 실습 |
|---|---|---|
| 2-01 | 연구변수의 조작적 정의 및 측정 | 데이터 사전과 원자료 열을 대조해 활동시간·이동거리·누움 비율·활력도 등 변수의 조작적 정의 및 단위 표 작성. |
| 2-02 | ChatGPT 기반 설문 및 측정 도구 제작 | 관찰기록 CSV 빈 양식을 만들고 개인 전공의 설문/실험 기록 양식으로 확장. 결측은 0이 아닌 빈 값으로 관리. |
| 2-03 | 측정의 신뢰도 및 타당도 | camera_coverage_pct와 vitality_score의 한계를 검토. 별도 교육용 설문 파일에서 α를 계산하되 실제 타당도 검증으로 해석하지 않는다. |
| 2-04 | 연구 데이터 수집 및 구조화 | 원자료 3종을 읽고 many_to_one 병합을 확인. 발현일 다음이 아닌 관찰일 다음 1~3일 라벨을 검산; 과거 변화량은 현재·미래값 제외. |
| 2-05 | ChatGPT 기반 데이터 전처리 및 검증 | 원자료 QC 5단계 적용, 4,783행의 QC 후보와 제공된 정제 4,269행, 공통 모델입력 4,029행을 구분. 원자료 수정 금지. |

## 2. ChatGPT Work에서 시작
1. 이 브랜치의 Code > Download ZIP으로 자료를 내려받아 압축을 해제한다. 또는 연결된 GitHub에서 **이 브랜치**의 파일을 열 수 있을 때 사용한다.
2. ChatGPT Work에 새 작업을 만들고 README.md, practice/WORK_PROMPTS.md 및 아래 입력 파일을 첨부한다. ZIP 처리에 제한이 있다면 필요한 개별 CSV/MD만 첨부한다.
3. practice/WORK_PROMPTS.md의 5개 프롬프트를 차시 순서대로 실행한다. 파일 분석/코드 실행 기능이 사용 가능할 때 실행하며, 실행이 필요하지만 불가능하면 Codex에서 실행하고 결과를 Work에 첨부한다.
4. 실제 산출물과 실행기록을 보존한다. 기존 참조 결과는 실행 후 검산용이다.

## 3. Codex에서 시작
Codex에서 로컬 또는 연결된 GitHub 저장소를 작업 대상으로 열고 현재 브랜치를 확인한다. 로컬 환경이라면 다음 명령을 사용한다.
```bash
git clone --branch jnu/day02-measurement-data https://github.com/lordet01/pig-vitality-disease-prediction-practice.git day02
cd day02
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-practice.txt
python practice/run.py --day 2
```
Codex 요청 예시: “AGENTS.md와 README.md를 읽고 Day 2의 입력 파일과 WORK_PROMPTS.md를 확인해 차시별 실습를 수행해 줘. 원본과 참조 결과는 수정하지 말고 work_outputs/day02/에 산출물과 실행 로그를 저장해. 실행 결과를 검산한 후 실패 및 한계를 기록해.”


## 4. 실습 입력 파일

- [`data/raw/pig_metadata.csv`](data/raw/pig_metadata.csv)
- [`data/raw/pig_daily_observations.csv`](data/raw/pig_daily_observations.csv)
- [`data/raw/disease_events.csv`](data/raw/disease_events.csv)
- [`data/clean/practice_dataset.csv`](data/clean/practice_dataset.csv)
- [`docs/02_data_dictionary.md`](docs/02_data_dictionary.md)
- [`practice/data/survey_demo.csv`](practice/data/survey_demo.csv)
- [`practice/data/observation_form.csv`](practice/data/observation_form.csv)

## 5. 산출물 및 예상 결과
QC 단계별 5,045→5,040→5,037→5,037→5,037→4,783행. 정제자료 4,269행, 공통 모델입력 4,029행. 기존 정제자료를 전처리 결과로 오인하지 않는다.

산출물 경로: `work_outputs/day02/` (자동 생성 및 직접 작성 혼합)
- `data_dictionary.md`
- `measurement_form.csv`
- `qc_log.csv`
- `qc_observations.csv`
- `analysis_input.csv`
- `split_summary.csv`
- `label_check.json`
- `survey_reliability.json`

- [실습 프롬프트](practice/WORK_PROMPTS.md)
- [데이터 구성](practice/DATA.md)
- [예상 결과 / 검산 기준](practice/EXPECTED.md)
- [Codex 지침](AGENTS.md)
- [연구윤리](docs/04_AI_research_ethics_checklist.md)

## 6. 전체 교육 브랜치
| 일자 | 날짜 | 모듈 | 브랜치 |
|---|---|---|---|
| Day 1 | 2027-01-14 | 양적 연구설계 통합 | [jnu/day01-research-design](https://github.com/lordet01/pig-vitality-disease-prediction-practice/tree/jnu/day01-research-design) |
| Day 2 | 2027-01-18 | 측정 도구·설문 설계와 데이터 수집 | [jnu/day02-measurement-data](https://github.com/lordet01/pig-vitality-disease-prediction-practice/tree/jnu/day02-measurement-data) |
| Day 3 | 2027-01-19 | 통계 분석 결과 해석 | [jnu/day03-statistical-analysis](https://github.com/lordet01/pig-vitality-disease-prediction-practice/tree/jnu/day03-statistical-analysis) |
| Day 4 | 2027-01-20 | 데이터 시각화 및 Figure 생성 | [jnu/day04-visualization](https://github.com/lordet01/pig-vitality-disease-prediction-practice/tree/jnu/day04-visualization) |
| Day 5 | 2027-01-21 | 연구 보고서 완성 및 발표 | [jnu/day05-research-report](https://github.com/lordet01/pig-vitality-disease-prediction-practice/tree/jnu/day05-research-report) |

GitHub는 자료 저장소이며 외부 AI 서비스는 사용하지 않는다. ChatGPT Work/Codex와 그 내부 Python 실행 환경만 활용한다.
