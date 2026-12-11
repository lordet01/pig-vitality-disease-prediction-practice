# DAY 03. 통계 분석 결과 해석
전남대학교 제5기 교수 AI ADVANCED 과정 | 2027-01-19

공통 연구: 카메라 기반 돼지 일별 활력도 변화와 향후 3일 이내 질병 위험 예측. 모든 데이터는 교육용 합성자료이다.

## 1. 학습 차시

| 차시 | 강의 제목 | 실습 |
|---|---|---|
| 3-01 | ChatGPT 자연어 데이터 분석 | 정제 CSV에서 양성·음성의 활력도 평균 및 split별 양성률을 출력하고 결측에 따른 n 차이 검산. |
| 3-02 | ChatGPT 기반 집단 비교 및 가설검정 | 별도 합성 stats_demo.csv에서 독립/대응 t-test, ANOVA, 카이제곱 예시 실행. 돼지 개체-일 자료의 반복측정을 설명하고 독립 표본 검정을 그대로 적용하지 않는다. |
| 3-03 | 상관관계 및 회귀분석 | 온도와 활력도 관계를 탐색하고, M0·M1·M2를 비교. 회귀계수는 표준화 및 class_weight 적용을 고려해 해석. |
| 3-04 | ChatGPT 기반 예측모델 검증 | 공통 완전행에서 train 적합, validation 민감도≥80% 후보 중 정밀도 최대 임계값, test 최종 평가. 동일 개체·시간 경계의 한계 명시. |
| 3-05 | 통계 결과 검증 및 학술적 해석 | 재실행 후 참조 AUPRC와 혼동행렬 대조. validation 목표가 test에서 보장되지 않는 이유 및 결론 작성. |

## 2. ChatGPT Work에서 시작
1. 이 브랜치의 Code > Download ZIP으로 자료를 내려받아 압축을 해제한다. 또는 연결된 GitHub에서 **이 브랜치**의 파일을 열 수 있을 때 사용한다.
2. ChatGPT Work에 새 작업을 만들고 README.md, practice/WORK_PROMPTS.md 및 아래 입력 파일을 첨부한다. ZIP 처리에 제한이 있다면 필요한 개별 CSV/MD만 첨부한다.
3. practice/WORK_PROMPTS.md의 5개 프롬프트를 차시 순서대로 실행한다. 파일 분석/코드 실행 기능이 사용 가능할 때 실행하며, 실행이 필요하지만 불가능하면 Codex에서 실행하고 결과를 Work에 첨부한다.
4. 실제 산출물과 실행기록을 보존한다. 기존 참조 결과는 실행 후 검산용이다.

## 3. Codex에서 시작
Codex에서 로컬 또는 연결된 GitHub 저장소를 작업 대상으로 열고 현재 브랜치를 확인한다. 로컬 환경이라면 다음 명령을 사용한다.
```bash
git clone --branch jnu/day03-statistical-analysis https://github.com/lordet01/pig-vitality-disease-prediction-practice.git day03
cd day03
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-practice.txt
python practice/run.py --day 3
```
Codex 요청 예시: “AGENTS.md와 README.md를 읽고 Day 3의 입력 파일과 WORK_PROMPTS.md를 확인해 차시별 실습를 수행해 줘. 원본과 참조 결과는 수정하지 말고 work_outputs/day03/에 산출물과 실행 로그를 저장해. 실행 결과를 검산한 후 실패 및 한계를 기록해.”


## 4. 실습 입력 파일

- [`data/clean/practice_dataset.csv`](data/clean/practice_dataset.csv)
- [`practice/data/stats_demo.csv`](practice/data/stats_demo.csv)
- [`docs/05_ai_prompt_template.md`](docs/05_ai_prompt_template.md)

## 5. 산출물 및 예상 결과
기존 노트북 기준 test n=666, 양성=25. AUPRC(M0/M1/M2)=0.051/0.488/0.759. 실행 후에만 참조값을 대조한다.

산출물 경로: `work_outputs/day03/` (자동 생성 및 직접 작성 혼합)
- `group_summary.csv`
- `split_summary.csv`
- `stats_demo_results.json`
- `model_comparison.csv`
- `test_predictions.csv`
- `model_coefficients.csv`
- `results_interpretation.md`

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
