# DAY 05. 연구 보고서 완성 및 발표
전남대학교 제5기 교수 AI ADVANCED 과정 | 2027-01-21

공통 연구: 카메라 기반 돼지 일별 활력도 변화와 향후 3일 이내 질병 위험 예측. 모든 데이터는 교육용 합성자료이다.

## 1. 학습 차시

| 차시 | 강의 제목 | 실습 |
|---|---|---|
| 5-01 | ChatGPT 기반 학술논문 구성 | 학술대회 초록 예제를 읽고 목적·방법·결과·고찰의 목차와 근거 파일 대응표 작성. |
| 5-02 | 서론 및 연구방법 작성 | Day1 설계서와 Day2 QC 로그를 근거로 Introduction·Methods 작성. DOI 및 원문 검증. |
| 5-03 | 연구결과 및 고찰 작성 | Day3 성능표, Day4 Figure를 연결해 Results·Discussion과 데이터/결과/활용/한계 결론 4문장 작성. |
| 5-04 | ChatGPT 기반 연구 리뷰 및 품질 개선 | Codex에서 재실행 후 결과표 대조. ChatGPT에 근거 없는 숫자, 허위 인용, 인과·진단 과잉 주장 검토 요청. |
| 5-05 | 연구성과 발표 및 전공별 확장 | 구조화 초록과 발표 슬라이드 목차를 작성. 전공별 데이터·측정·분석 구조로 치환한 연구 아이디어 1개. |

## 2. ChatGPT Work에서 시작
1. 이 브랜치의 Code > Download ZIP으로 자료를 내려받아 압축을 해제한다. 또는 연결된 GitHub에서 **이 브랜치**의 파일을 열 수 있을 때 사용한다.
2. ChatGPT Work에 새 작업을 만들고 README.md, practice/WORK_PROMPTS.md 및 아래 입력 파일을 첨부한다. ZIP 처리에 제한이 있다면 필요한 개별 CSV/MD만 첨부한다.
3. practice/WORK_PROMPTS.md의 5개 프롬프트를 차시 순서대로 실행한다. 파일 분석/코드 실행 기능이 사용 가능할 때 실행하며, 실행이 필요하지만 불가능하면 Codex에서 실행하고 결과를 Work에 첨부한다.
4. 실제 산출물과 실행기록을 보존한다. 기존 참조 결과는 실행 후 검산용이다.

## 3. Codex에서 시작
Codex에서 로컬 또는 연결된 GitHub 저장소를 작업 대상으로 열고 현재 브랜치를 확인한다. 로컬 환경이라면 다음 명령을 사용한다.
```bash
git clone --branch jnu/day05-research-report https://github.com/lordet01/pig-vitality-disease-prediction-practice.git day05
cd day05
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-practice.txt
python practice/run.py --day all
```
Codex 요청 예시: “AGENTS.md와 README.md를 읽고 Day 5의 입력 파일과 WORK_PROMPTS.md를 확인해 Day 1~4 재현 후 보고서를 수행해 줘. 원본과 참조 결과는 수정하지 말고 work_outputs/day05/에 산출물과 실행 로그를 저장해. 실행 결과를 검산한 후 실패 및 한계를 기록해.”


`--day all`은 Day 1~4의 데이터·코드 산출물을 생성한다. 보고서/초록/발표자료는 Work 또는 Codex에서 practice/REPORT_TEMPLATE.md를 바탕으로 작성한다. 자동 생성 수치로 논문을 완성했다고 간주하지 않는다.

## 4. 실습 입력 파일

- [`paper/kvma_conference_draft.tex`](paper/kvma_conference_draft.tex)
- [`docs/04_AI_research_ethics_checklist.md`](docs/04_AI_research_ethics_checklist.md)
- [`docs/01_experiment_plan.md`](docs/01_experiment_plan.md)
- [`results/thesis_model_comparison.csv`](results/thesis_model_comparison.csv)
- [`results/thesis_exclusion_log.csv`](results/thesis_exclusion_log.csv)

## 5. 산출물 및 예상 결과
실제 실행 결과 또는 명시된 저장소 참조값을 사용한 IMRaD 보고서·초록·발표 목차. 외부 검증 부재와 합성자료 한계 포함.

산출물 경로: `work_outputs/day05/` (자동 생성 및 직접 작성 혼합)
- `research_report.md`
- `abstract.md`
- `slides_outline.md`
- `evidence_map.md`
- `review_log.md`
- `ai_usage_log.md`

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
