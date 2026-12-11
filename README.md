# DAY 04. 데이터 시각화 및 Figure 생성
전남대학교 제5기 교수 AI ADVANCED 과정 | 2027-01-20

공통 연구: 카메라 기반 돼지 일별 활력도 변화와 향후 3일 이내 질병 위험 예측. 모든 데이터는 교육용 합성자료이다.

## 1. 학습 차시

| 차시 | 강의 제목 | 실습 |
|---|---|---|
| 4-01 | 연구 데이터 시각화 전략 | 양성·음성 변화량, 온도와 활력도, 발현 전 7일 추이에 알맞은 그래프 선정 및 Figure 설계표 작성. |
| 4-02 | 자연어 기반 그래프 자동 생성 | 실제 CSV의 활력도 Box plot과 온도 산점도 생성. 입력 열·표본수·결측 처리 검산. |
| 4-03 | 학술논문용 Figure 고도화 | 발현일 기준 -7~-1일 평균 궤적 생성, 일별 n 표시. PNG 300dpi와 PDF/SVG 출력. |
| 4-04 | 연구모형 및 방법론 도식화 | 5,045→4,783 QC 후보와 별도 정제자료 4,269→4,029 모델 입력을 구분한 흐름도 작성. 확인되지 않은 중간 제외 사유를 채우지 않는다. |
| 4-05 | 논문용 Table 및 Figure 완성 | 동일 test의 PR Curve와 모델 성능표 제작. 저장소 기존 test predictions를 쓰면 출처를 명시하고 Day3 결과와 혼합하지 않는다. |

## 2. ChatGPT Work에서 시작
1. 이 브랜치의 Code > Download ZIP으로 자료를 내려받아 압축을 해제한다. 또는 연결된 GitHub에서 **이 브랜치**의 파일을 열 수 있을 때 사용한다.
2. ChatGPT Work에 새 작업을 만들고 README.md, practice/WORK_PROMPTS.md 및 아래 입력 파일을 첨부한다. ZIP 처리에 제한이 있다면 필요한 개별 CSV/MD만 첨부한다.
3. practice/WORK_PROMPTS.md의 5개 프롬프트를 차시 순서대로 실행한다. 파일 분석/코드 실행 기능이 사용 가능할 때 실행하며, 실행이 필요하지만 불가능하면 Codex에서 실행하고 결과를 Work에 첨부한다.
4. 실제 산출물과 실행기록을 보존한다. 기존 참조 결과는 실행 후 검산용이다.

## 3. Codex에서 시작
Codex에서 로컬 또는 연결된 GitHub 저장소를 작업 대상으로 열고 현재 브랜치를 확인한다. 로컬 환경이라면 다음 명령을 사용한다.
```bash
git clone --branch jnu/day04-visualization https://github.com/lordet01/pig-vitality-disease-prediction-practice.git day04
cd day04
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-practice.txt
python practice/run.py --day 4
```
Codex 요청 예시: “AGENTS.md와 README.md를 읽고 Day 4의 입력 파일과 WORK_PROMPTS.md를 확인해 차시별 실습를 수행해 줘. 원본과 참조 결과는 수정하지 말고 work_outputs/day04/에 산출물과 실행 로그를 저장해. 실행 결과를 검산한 후 실패 및 한계를 기록해.”

Day 3에서 생성한 결과를 재사용하려면 먼저 이 작업 폴더에서 `python practice/run.py --day 3`을 실행한 뒤 `python practice/run.py --day 4 --figure-source fresh`를 실행한다. 기본 `reference`는 저장소에 기록된 예측결과를 사용한다.


## 4. 실습 입력 파일

- [`data/clean/practice_dataset.csv`](data/clean/practice_dataset.csv)
- [`data/raw/disease_events.csv`](data/raw/disease_events.csv)
- [`results/thesis_model_comparison.csv`](results/thesis_model_comparison.csv)
- [`results/thesis_test_predictions.csv`](results/thesis_test_predictions.csv)

## 5. 산출물 및 예상 결과
3개 데이터 기반 Figure와 분석 파이프라인 도식, 결과표·Caption. 발현 7일 전 평균 53.318, 1일 전 32.166(교육용 합성데이터).

산출물 경로: `work_outputs/day04/` (자동 생성 및 직접 작성 혼합)
- `fig01_eda.png/.pdf/.svg`
- `fig02_trajectory.png/.pdf/.svg`
- `fig03_pr_curve.png/.pdf/.svg`
- `fig04_pipeline.png/.pdf/.svg`
- `trajectory.csv`
- `model_comparison.csv`
- `captions.md`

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
