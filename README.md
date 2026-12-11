# DAY 01. 양적 연구설계 통합
전남대학교 제5기 교수 AI ADVANCED 과정 | 2027-01-14

공통 연구: 카메라 기반 돼지 일별 활력도 변화와 향후 3일 이내 질병 위험 예측. 모든 데이터는 교육용 합성자료이다.

## 1. 학습 차시

| 차시 | 강의 제목 | 실습 |
|---|---|---|
| 1-01 | ChatGPT와 양적연구 방법론 | 실험계획서를 읽고 관측단위와 예측목표를 정의. 연구질문 한 문장과 허용되는 주장/금지되는 주장 작성. |
| 1-02 | ChatGPT 기반 선행연구 탐색 및 분석 | 검색으로 관련 논문 2~3편을 찾고 원문/DOI를 대조해 연구대상·방법·결과·한계 비교표 작성. 확인하지 못한 항목은 미확인으로 표시. |
| 1-03 | 연구질문 및 변수 구체화 | 개체-일, 8돈방·120두·42일, 결과변수 disease_next_3d를 정의. 데이터 사전의 실제 열로 변수 분류표 작성. |
| 1-04 | ChatGPT 기반 연구모형 및 가설 설계 | M0/M1/M2 연구모형과 H1~H3의 검증 방법을 정의하고, 교란·측정오차를 구분. 인과 화살표로 단정하지 않는다. |
| 1-05 | 양적연구 설계서 작성 | 연구질문, 가설, 변수, QC 및 시간순 분할, AUPRC/민감도/경보량을 사전 고정해 설계서 작성. 전공별 확장 질문 1개 추가. |

## 2. ChatGPT Work에서 시작
1. 이 브랜치의 Code > Download ZIP으로 자료를 내려받아 압축을 해제한다. 또는 연결된 GitHub에서 **이 브랜치**의 파일을 열 수 있을 때 사용한다.
2. ChatGPT Work에 새 작업을 만들고 README.md, practice/WORK_PROMPTS.md 및 아래 입력 파일을 첨부한다. ZIP 처리에 제한이 있다면 필요한 개별 CSV/MD만 첨부한다.
3. practice/WORK_PROMPTS.md의 5개 프롬프트를 차시 순서대로 실행한다. 파일 분석/코드 실행 기능이 사용 가능할 때 실행하며, 실행이 필요하지만 불가능하면 Codex에서 실행하고 결과를 Work에 첨부한다.
4. 실제 산출물과 실행기록을 보존한다. 기존 참조 결과는 실행 후 검산용이다.

## 3. Codex에서 시작
Codex에서 로컬 또는 연결된 GitHub 저장소를 작업 대상으로 열고 현재 브랜치를 확인한다. 로컬 환경이라면 다음 명령을 사용한다.
```bash
git clone --branch jnu/day01-research-design https://github.com/lordet01/pig-vitality-disease-prediction-practice.git day01
cd day01
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-practice.txt
python practice/run.py --day 1
```
Codex 요청 예시: “AGENTS.md와 README.md를 읽고 Day 1의 입력 파일과 WORK_PROMPTS.md를 확인해 차시별 실습를 수행해 줘. 원본과 참조 결과는 수정하지 말고 work_outputs/day01/에 산출물과 실행 로그를 저장해. 실행 결과를 검산한 후 실패 및 한계를 기록해.”


## 4. 실습 입력 파일

- [`docs/01_experiment_plan.md`](docs/01_experiment_plan.md)
- [`docs/02_data_dictionary.md`](docs/02_data_dictionary.md)
- [`docs/05_ai_prompt_template.md`](docs/05_ai_prompt_template.md)
- [`dataset_summary.json`](dataset_summary.json)

## 5. 산출물 및 예상 결과
연구계획서, 문헌비교표, 변수 분류표, 연구모형. 수치의 우열이나 기존 test 성능은 보지 않고 분석계획을 먼저 고정한다.

산출물 경로: `work_outputs/day01/` (자동 생성 및 직접 작성 혼합)
- `research_plan.md`
- `literature_matrix.md`
- `variable_map.csv`
- `research_model.md`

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
